/* ============================================================================
 * SnowModGopLogoDxe.c - Low-coupling UEFI DXE driver for SnowMod-X99BIOS (v2)
 *                       Centralized source (common/src/SnowModGopLogoDxe.c)
 *
 * Module GUID : 5A90D302-99B1-4C53-A100-536E6F77474F
 * DEPEX       : TRUE
 *
 * Two independent, zero-patch mechanisms (leaves AMITSE/GraphicsConsole untouched):
 *   1. GOP-to-EDID synchronization (v2 safety-clamped): listens for GOP and
 *      EDID_ACTIVE protocols, validates real monitor EDID DTD #1, clamps
 *      candidate physical GOP modes to <= (origW, origH), leaves native EDID
 *      untouched when already supported or when no valid real EDID exists
 *      (preventing Out-of-Range black screens on 1080p/VGA/CSM displays), and
 *      otherwise updates EFI_EDID_ACTIVE_PROTOCOL DTD #1 to the highest safe
 *      mode (restored on ReadyToBoot).
 *   2. EFI_OEM_BADGING_PROTOCOL: renders an 8-bit grayscale BMP scaled down
 *      proportionally to ~18.5% of the active GOP screen height (492x400 1:1
 *      on 4K 2160p, area-averaged integer box-filter on lower resolutions),
 *      returning Attribute = 8 (CA_AttributeLogo) for Windows BGRT compliance.
 *   3. Volatile runtime diagnostic variable "SnowModGopDiag" (BS|RT, non-NV).
 * ==========================================================================*/

typedef unsigned long long u64;
typedef unsigned int       u32;
typedef unsigned short     u16;
typedef unsigned char      u8;
typedef unsigned long long uptr;
typedef u64                efi_status_t;

#ifdef HOST_TEST
#define EFIAPI
#else
#define EFIAPI __cdecl
#endif

#include "snowmod_logo_492x400.h"

#define EFI_SUCCESS            0ULL
#define EFI_LOAD_ERROR         0x8000000000000001ULL
#define EFI_INVALID_PARAMETER  0x8000000000000002ULL
#define EFI_OUT_OF_RESOURCES   0x8000000000000009ULL
#define EFI_NOT_FOUND          0x800000000000000EULL

#define TPL_CALLBACK           8ULL
#define EVT_NOTIFY_SIGNAL      0x00000200U
#define EFI_BOOT_SERVICES_DATA 4U
#define BY_PROTOCOL            2U
#define EFI_NATIVE_INTERFACE   0U

#define EFI_VARIABLE_BOOTSERVICE_ACCESS 0x00000002U
#define EFI_VARIABLE_RUNTIME_ACCESS     0x00000004U

#define MAX_DIAG_MODES 16U

typedef struct { u32 a; u16 b; u16 c; u8 d[8]; } efi_guid_t;

typedef struct {
    u64 Signature; u32 Revision; u32 HeaderSize; u32 Crc32; u32 Reserved;
} table_header_t;

typedef struct {
    u32 Version;
    u32 HorizontalResolution;
    u32 VerticalResolution;
    u32 PixelFormat;
    u32 PixelInformation[4];
    u32 PixelsPerScanLine;
} gop_mode_info_t;

typedef struct {
    u32              MaxMode;
    u32              Mode;
    gop_mode_info_t *Info;
    uptr             SizeOfInfo;
    u64              FrameBufferBase;
    uptr             FrameBufferSize;
} gop_mode_t;

typedef struct gop_protocol_s gop_protocol_t;
struct gop_protocol_s {
    efi_status_t (EFIAPI *QueryMode)(
        gop_protocol_t   *This,
        u32               ModeNumber,
        uptr             *SizeOfInfo,
        gop_mode_info_t **Info
    );
    efi_status_t (EFIAPI *SetMode)(gop_protocol_t *This, u32 ModeNumber);
    void *Blt;
    gop_mode_t *Mode;
};

typedef struct {
    u32  SizeOfEdid;
    u32  _pad;
    u8  *Edid;
} edid_active_protocol_t;

typedef struct oem_badging_protocol_s oem_badging_protocol_t;
struct oem_badging_protocol_s {
    efi_status_t (EFIAPI *GetImage)(
        oem_badging_protocol_t *This,
        u32  *Instance,
        u32  *Format,
        u8  **ImageData,
        uptr *ImageSize,
        u32  *Attribute,
        uptr *CoordinateX,
        uptr *CoordinateY
    );
};

typedef struct {
    table_header_t Hdr;
    void *RaiseTPL;
    void *RestoreTPL;
    void *AllocatePages;
    void *FreePages;
    void *GetMemoryMap;
    efi_status_t (EFIAPI *AllocatePool)(u32 PoolType, uptr Size, void **Buffer);
    efi_status_t (EFIAPI *FreePool)(void *Buffer);
    efi_status_t (EFIAPI *CreateEvent)(u32 Type, uptr NotifyTpl, void *NotifyFunction,
                                       void *NotifyContext, void **Event);
    void *SetTimer;
    void *WaitForEvent;
    void *SignalEvent;
    void *CloseEvent;
    void *CheckEvent;
    efi_status_t (EFIAPI *InstallProtocolInterface)(void **Handle, const efi_guid_t *Protocol,
                                                    u32 InterfaceType, void *Interface);
    void *ReinstallProtocolInterface;
    void *UninstallProtocolInterface;
    efi_status_t (EFIAPI *HandleProtocol)(void *Handle, const efi_guid_t *Protocol, void **Interface);
    void *Reserved;
    efi_status_t (EFIAPI *RegisterProtocolNotify)(const efi_guid_t *Protocol, void *Event,
                                                  void **Registration);
    void *LocateHandle;
    void *LocateDevicePath;
    void *InstallConfigurationTable;
    void *LoadImage;
    void *StartImage;
    void *Exit;
    void *UnloadImage;
    void *ExitBootServices;
    void *GetNextMonotonicCount;
    void *Stall;
    void *SetWatchdogTimer;
    void *ConnectController;
    void *DisconnectController;
    void *OpenProtocol;
    void *CloseProtocol;
    void *OpenProtocolInformation;
    void *ProtocolsPerHandle;
    efi_status_t (EFIAPI *LocateHandleBuffer)(u32 SearchType, const efi_guid_t *Protocol,
                                              void *SearchKey, uptr *NoHandles, void ***Buffer);
    efi_status_t (EFIAPI *LocateProtocol)(const efi_guid_t *Protocol, void *Registration,
                                          void **Interface);
    void *InstallMultipleProtocolInterfaces;
    void *UninstallMultipleProtocolInterfaces;
    void *CalculateCrc32;
    void *CopyMem;
    void *SetMem;
    efi_status_t (EFIAPI *CreateEventEx)(u32 Type, uptr NotifyTpl, void *NotifyFunction,
                                         const void *NotifyContext, const efi_guid_t *EventGroup,
                                         void **Event);
} boot_services_t;

typedef struct {
    table_header_t Hdr;
    void *GetTime;
    void *SetTime;
    void *GetWakeupTime;
    void *SetWakeupTime;
    void *SetVirtualAddressMap;
    void *ConvertPointer;
    void *GetVariable;
    void *GetNextVariableName;
    efi_status_t (EFIAPI *SetVariable)(u16 *VariableName, const efi_guid_t *VendorGuid,
                                       u32 Attributes, uptr DataSize, void *Data);
} runtime_services_t;

typedef struct {
    table_header_t Hdr;
    u16 *FirmwareVendor;
    u32  FirmwareRevision;
    void *ConsoleInHandle;     void *ConIn;
    void *ConsoleOutHandle;    void *ConOut;
    void *StandardErrorHandle; void *StdErr;
    runtime_services_t *RuntimeServices;
    boot_services_t    *BootServices;
} system_table_t;

#pragma pack(push, 1)
typedef struct {
    u32 signature;       /* 'SMGL' = 0x4C474D53 */
    u32 version;         /* 1 */
    u32 gop_mode_count;
    u32 recorded_modes;
    u32 orig_edid_present;
    u32 orig_edid_w;
    u32 orig_edid_h;
    u32 orig_edid_pref_flag;
    u32 best_w;
    u32 best_h;
    u32 edid_action;     /* 0=untouched, 1=installed_new, 2=swapped_ptr */
    u32 getimage_calls;
    u32 screen_w;
    u32 screen_h;
    u32 logo_w;
    u32 logo_h;
    u32 modes_w[MAX_DIAG_MODES];
    u32 modes_h[MAX_DIAG_MODES];
} snowmod_gop_diag_t;
#pragma pack(pop)

/* ---- Helpers (zero CRT / zero intrinsic memset/memcpy) ---- */

static void ZeroBytes(u8 *dst, uptr len)
{
    volatile u8 *p = (volatile u8 *)dst;
    uptr i;
    for (i = 0; i < len; ++i) {
        p[i] = 0;
    }
}

static void WriteLe16(u8 *p, u16 v)
{
    p[0] = (u8)(v & 0xFFU);
    p[1] = (u8)((v >> 8) & 0xFFU);
}

static void WriteLe32(u8 *p, u32 v)
{
    p[0] = (u8)(v & 0xFFU);
    p[1] = (u8)((v >> 8) & 0xFFU);
    p[2] = (u8)((v >> 16) & 0xFFU);
    p[3] = (u8)((v >> 24) & 0xFFU);
}

static void ComputeTargetLogoDims(u32 screenW, u32 screenH, u32 *outW, u32 *outH)
{
    u32 tw, th, maxW, maxH;

    if (screenW == 0U || screenH == 0U) {
        screenW = 1024U;
        screenH = 768U;
    }

    th = (screenH * 185U + 500U) / 1000U;
    if (th > LOGO_SRC_H) {
        th = LOGO_SRC_H;
    }
    if (th < 120U) {
        th = 120U;
    }

    maxH = (screenH * 38U) / 100U;
    if (maxH >= 16U && th > maxH) {
        th = maxH;
    }

    if (th == LOGO_SRC_H) {
        tw = LOGO_SRC_W;
    } else {
        tw = (LOGO_SRC_W * th + (LOGO_SRC_H / 2U)) / LOGO_SRC_H;
        tw = (tw + 3U) & ~3U;
    }

    maxW = ((screenW * 38U) / 100U) & ~3U;
    if (maxW >= 16U && tw > maxW) {
        tw = maxW;
        th = (tw * LOGO_SRC_H + (LOGO_SRC_W / 2U)) / LOGO_SRC_W;
        if (th == 0U) {
            th = 1U;
        }
    }

    if (tw < 4U) {
        tw = 4U;
    }
    if (th < 4U) {
        th = 4U;
    }

    *outW = tw;
    *outH = th;
}

static void RenderGrayscaleBmp(u8 *buf, u32 tw, u32 th)
{
    u32 pixelBytes = tw * th;
    u32 totalSize  = 54U + 1024U + pixelBytes;
    u8 *pal        = buf + 54U;
    u8 *pixels     = buf + 1078U;
    u32 i, x, y;

    ZeroBytes(buf, 54U);

    /* BITMAPFILEHEADER (14 bytes) */
    buf[0] = 'B';
    buf[1] = 'M';
    WriteLe32(buf + 2U, totalSize);
    WriteLe32(buf + 10U, 1078U);

    /* BITMAPINFOHEADER (40 bytes) */
    WriteLe32(buf + 14U, 40U);
    WriteLe32(buf + 18U, tw);
    WriteLe32(buf + 22U, th);
    WriteLe16(buf + 26U, 1U);
    WriteLe16(buf + 28U, 8U);
    WriteLe32(buf + 30U, 0U);
    WriteLe32(buf + 34U, pixelBytes);
    WriteLe32(buf + 38U, 2835U);
    WriteLe32(buf + 42U, 2835U);
    WriteLe32(buf + 46U, 256U);
    WriteLe32(buf + 50U, 0U);

    /* 256-entry grayscale palette */
    for (i = 0U; i < 256U; ++i) {
        u8 *entry = pal + i * 4U;
        entry[0] = (u8)i;
        entry[1] = (u8)i;
        entry[2] = (u8)i;
        entry[3] = 0U;
    }

    /* Bottom-up BMP rows */
    if (tw == LOGO_SRC_W && th == LOGO_SRC_H) {
        for (y = 0U; y < th; ++y) {
            const u8 *src = gLogoMaster + (LOGO_SRC_H - 1U - y) * LOGO_SRC_W;
            u8 *dst = pixels + y * tw;
            for (x = 0U; x < tw; ++x) {
                dst[x] = src[x];
            }
        }
    } else {
        for (y = 0U; y < th; ++y) {
            u32 srcY  = th - 1U - y;
            u32 sy0   = (srcY * LOGO_SRC_H) / th;
            u32 sy1   = ((srcY + 1U) * LOGO_SRC_H + th - 1U) / th;
            u8 *dst   = pixels + y * tw;
            if (sy1 <= sy0) {
                sy1 = sy0 + 1U;
            }
            if (sy1 > LOGO_SRC_H) {
                sy1 = LOGO_SRC_H;
            }
            for (x = 0U; x < tw; ++x) {
                u32 sx0 = (x * LOGO_SRC_W) / tw;
                u32 sx1 = ((x + 1U) * LOGO_SRC_W + tw - 1U) / tw;
                u32 sum = 0U;
                u32 cnt = 0U;
                u32 sy, sx;
                if (sx1 <= sx0) {
                    sx1 = sx0 + 1U;
                }
                if (sx1 > LOGO_SRC_W) {
                    sx1 = LOGO_SRC_W;
                }
                for (sy = sy0; sy < sy1; ++sy) {
                    const u8 *row = gLogoMaster + sy * LOGO_SRC_W;
                    for (sx = sx0; sx < sx1; ++sx) {
                        sum += (u32)row[sx];
                        ++cnt;
                    }
                }
                dst[x] = (u8)((sum + (cnt >> 1U)) / cnt);
            }
        }
    }
}

#ifdef HOST_TEST

#include <stdio.h>
#include <stdlib.h>

static int WriteTestBmp(const char *path, u32 screenW, u32 screenH)
{
    u32 tw, th, sz;
    u8 *buf;
    FILE *fp;
    ComputeTargetLogoDims(screenW, screenH, &tw, &th);
    sz = 54U + 1024U + tw * th;
    buf = (u8 *)malloc(sz);
    if (!buf) {
        return 1;
    }
    RenderGrayscaleBmp(buf, tw, th);
    fp = fopen(path, "wb");
    if (!fp) {
        free(buf);
        return 1;
    }
    fwrite(buf, 1, sz, fp);
    fclose(fp);
    free(buf);
    printf("Screen %ux%u -> BMP %ux%u (%u bytes) -> %s\n", screenW, screenH, tw, th, sz, path);
    return 0;
}

int main(int argc, char **argv)
{
    const char *dir = (argc > 1) ? argv[1] : ".";
    char path[512];
    snprintf(path, sizeof(path), "%s\\test_4k.bmp", dir);
    if (WriteTestBmp(path, 3840U, 2160U)) return 1;
    snprintf(path, sizeof(path), "%s\\test_2k.bmp", dir);
    if (WriteTestBmp(path, 2560U, 1440U)) return 1;
    snprintf(path, sizeof(path), "%s\\test_1080p.bmp", dir);
    if (WriteTestBmp(path, 1920U, 1080U)) return 1;
    snprintf(path, sizeof(path), "%s\\test_768p.bmp", dir);
    if (WriteTestBmp(path, 1024U, 768U)) return 1;
    return 0;
}

#else /* UEFI DXE Driver build */

/* ---- Static Protocol GUIDs ---- */

static const efi_guid_t gEfiGraphicsOutputProtocolGuid = {
    0x9042A9DEU, 0x23DCU, 0x4A38U, { 0x96,0xFB,0x7A,0xDE,0xD0,0x80,0x51,0x6A }
};

static const efi_guid_t gEfiDevicePathProtocolGuid = {
    0x09576E91U, 0x6D3FU, 0x11D2U, { 0x8E,0x39,0x00,0xA0,0xC9,0x69,0x72,0x3B }
};

static const efi_guid_t gEfiEdidActiveProtocolGuid = {
    0xBD8C1056U, 0x9F36U, 0x44ECU, { 0x92,0xA8,0xA6,0x33,0x7F,0x81,0x79,0x86 }
};

static const efi_guid_t gEfiOemBadgingProtocolGuid = {
    0x170E13C0U, 0xBF1BU, 0x4218U, { 0x87,0x1D,0x2A,0xBD,0xC6,0xF8,0x87,0xBC }
};

static const efi_guid_t gReadyToBootGuid = {
    0x7CE88FB3U, 0x4BD7U, 0x4679U, { 0x87,0xA8,0xA8,0xD8,0xDE,0xE5,0x0D,0x2B }
};

/* Module & volatile diag variable GUID: {5A90D302-99B1-4C53-A100-536E6F77474F} */
static const efi_guid_t gSnowModDiagGuid = {
    0x5A90D302U, 0x99B1U, 0x4C53U, { 0xA1,0x00,0x53,0x6E,0x6F,0x77,0x47,0x4F }
};

/* ---- Mutable globals (.data anchor + driver state) ---- */

static u32 gDataAnchor = 0x534D474CU; /* 'SMGL' ensures non-empty .data RawSize */

static boot_services_t    *gBS = 0;
static runtime_services_t *gRT = 0;

static void *gGopNotifyEvent  = 0;
static void *gEdidNotifyEvent = 0;
static void *gGopReg          = 0;
static void *gEdidReg         = 0;
static void *gReadyToBootEvt  = 0;
static void *gBadgingHandle   = 0;
static void *gSynthEdidHandle = 0;

static u8 gSynthEdidBuf[128];
static edid_active_protocol_t gSynthEdidProto = { 128U, 0U, gSynthEdidBuf };

static edid_active_protocol_t *gSavedEdidProto = 0;
static u32                     gSavedEdidSize  = 0U;
static u8                     *gSavedEdidPtr   = 0;

static snowmod_gop_diag_t gDiag;
static u16 gDiagVarName[] = L"SnowModGopDiag";

static efi_status_t EFIAPI BadgingGetImage(
    oem_badging_protocol_t *This,
    u32  *Instance,
    u32  *Format,
    u8  **ImageData,
    uptr *ImageSize,
    u32  *Attribute,
    uptr *CoordinateX,
    uptr *CoordinateY
);

static oem_badging_protocol_t gBadgingProto = { BadgingGetImage };

/* Non-empty .reloc anchor so PeCoffLoader finds a valid DIR64 relocation table. */
static const void * volatile const gRelocAnchor[] = {
    &gEfiGraphicsOutputProtocolGuid,
    &gEfiDevicePathProtocolGuid,
    &gEfiEdidActiveProtocolGuid,
    &gEfiOemBadgingProtocolGuid,
    &gReadyToBootGuid,
    &gSnowModDiagGuid,
    &gSynthEdidProto,
    &gBadgingProto,
    gSynthEdidBuf,
    gDiagVarName
};

static void PublishDiagVar(void)
{
    if (!gRT || !gRT->SetVariable) {
        return;
    }
    gDiag.signature = gDataAnchor;
    gDiag.version   = 2U;
    gRT->SetVariable(
        gDiagVarName,
        &gSnowModDiagGuid,
        EFI_VARIABLE_BOOTSERVICE_ACCESS | EFI_VARIABLE_RUNTIME_ACCESS,
        sizeof(gDiag),
        &gDiag
    );
}

static void BuildSyntheticEdid(u8 *edid, u32 w, u32 h)
{
    u32 sum = 0U;
    u32 i;

    ZeroBytes(edid, 128U);

    /* Standard EDID 1.3 header */
    for (i = 1U; i <= 6U; ++i) {
        edid[i] = 0xFFU;
    }
    /* Manufacturer "SMG", product 0x0001, v1.3 */
    edid[0x08] = 0x4DU;
    edid[0x09] = 0xA7U;
    edid[0x0A] = 0x01U;
    edid[0x12] = 0x01U;
    edid[0x13] = 0x03U;
    edid[0x14] = 0x80U; /* Digital input */
    edid[0x18] = 0x02U; /* Preferred timing mode bit required by AMITSE 0x2ED70 */

    /* DTD #1 at 0x36: non-zero pixel clock + active W x H */
    edid[0x36] = 0x02U;
    edid[0x37] = 0x3AU;
    edid[0x38] = (u8)(w & 0xFFU);
    edid[0x39] = 0x80U;
    edid[0x3A] = (u8)((w >> 4) & 0xF0U);
    edid[0x3B] = (u8)(h & 0xFFU);
    edid[0x3C] = 0x20U;
    edid[0x3D] = (u8)((h >> 4) & 0xF0U);

    /* Monitor name descriptor dummy tag at 0x48 */
    edid[0x48 + 3] = 0xFCU;
    edid[0x48 + 5] = 'S';
    edid[0x48 + 6] = 'M';
    edid[0x48 + 7] = 'G';
    edid[0x48 + 8] = '\n';

    for (i = 0U; i < 127U; ++i) {
        sum += (u32)edid[i];
    }
    edid[127] = (u8)((256U - (sum & 0xFFU)) & 0xFFU);
}

static int ParseValidEdidDtd1(const u8 *e, u32 sz, u32 *outW, u32 *outH, u32 *outPref)
{
    u32 w, h;

    if (!e || sz < 128U) {
        return 0;
    }
    /* Standard EDID 1.x 8-byte header: 00 FF FF FF FF FF FF 00 */
    if (e[0] != 0x00U || e[1] != 0xFFU || e[2] != 0xFFU || e[3] != 0xFFU ||
        e[4] != 0xFFU || e[5] != 0xFFU || e[6] != 0xFFU || e[7] != 0x00U) {
        return 0;
    }
    /* Non-zero DTD #1 pixel clock indicates a real timing descriptor */
    if ((e[0x36] | e[0x37]) == 0U) {
        return 0;
    }

    w = (((u32)(e[0x3A] & 0xF0U)) << 4U) + (u32)e[0x38];
    h = (((u32)(e[0x3D] & 0xF0U)) << 4U) + (u32)e[0x3B];
    if (w < 640U || h < 480U || w > 8192U || h > 8192U) {
        return 0;
    }

    *outW    = w;
    *outH    = h;
    *outPref = (u32)(e[0x18] & 0x02U);
    return 1;
}

static edid_active_protocol_t *FindRealEdidActiveProtocol(void)
{
    uptr handleCount = 0U;
    void **handles   = 0;
    edid_active_protocol_t *found = 0;
    uptr i;

    if (!gBS || !gBS->LocateHandleBuffer || !gBS->HandleProtocol) {
        return 0;
    }
    if (gBS->LocateHandleBuffer(BY_PROTOCOL, &gEfiEdidActiveProtocolGuid, 0,
                                &handleCount, &handles) != EFI_SUCCESS || !handles) {
        return 0;
    }

    for (i = 0U; i < handleCount; ++i) {
        edid_active_protocol_t *cand = 0;
        if (handles[i] == gSynthEdidHandle) {
            continue;
        }
        if (gBS->HandleProtocol(handles[i], &gEfiEdidActiveProtocolGuid, (void **)&cand) == EFI_SUCCESS &&
            cand && cand != &gSynthEdidProto) {
            found = cand;
            break;
        }
    }
    gBS->FreePool(handles);
    return found;
}

static void SyncEdidToBestGopMode(void)
{
    uptr handleCount = 0U;
    void **handles   = 0;
    gop_protocol_t *physGop = 0;
    uptr i;
    u32 m, maxMode;
    u32 bestW = 0U, bestH = 0U;
    u64 bestArea = 0ULL;
    u32 fallbackW = 0U, fallbackH = 0U;
    u64 fallbackArea = 0ULL;
    edid_active_protocol_t *curEdid = 0;
    const u8 *origEdidPtr = 0;
    u32 origEdidSz = 0U;
    u32 origW = 0U, origH = 0U, origPref = 0U;
    int hasValidOrigEdid = 0;
    u32 origModeSupported = 0U;

    if (!gBS || !gBS->LocateHandleBuffer || !gBS->HandleProtocol || !gBS->LocateProtocol) {
        return;
    }

    if (gBS->LocateHandleBuffer(BY_PROTOCOL, &gEfiGraphicsOutputProtocolGuid, 0,
                                &handleCount, &handles) != EFI_SUCCESS || !handles) {
        return;
    }

    for (i = 0U; i < handleCount; ++i) {
        void *dp = 0;
        gop_protocol_t *cand = 0;
        if (gBS->HandleProtocol(handles[i], &gEfiDevicePathProtocolGuid, &dp) == EFI_SUCCESS && dp) {
            if (gBS->HandleProtocol(handles[i], &gEfiGraphicsOutputProtocolGuid, (void **)&cand) == EFI_SUCCESS &&
                cand && cand->QueryMode && cand->Mode) {
                physGop = cand;
                break;
            }
        }
    }
    gBS->FreePool(handles);

    if (!physGop || !physGop->Mode) {
        return;
    }

    curEdid = gSavedEdidProto ? gSavedEdidProto : FindRealEdidActiveProtocol();
    if (gSavedEdidProto) {
        origEdidPtr = gSavedEdidPtr;
        origEdidSz  = gSavedEdidSize;
    } else if (curEdid && curEdid->Edid != gSynthEdidBuf) {
        origEdidPtr = curEdid->Edid;
        origEdidSz  = curEdid->SizeOfEdid;
    }

    hasValidOrigEdid = ParseValidEdidDtd1(origEdidPtr, origEdidSz, &origW, &origH, &origPref);
    if (hasValidOrigEdid) {
        gDiag.orig_edid_present   = 1U;
        gDiag.orig_edid_w         = origW;
        gDiag.orig_edid_h         = origH;
        gDiag.orig_edid_pref_flag = origPref;
    } else {
        gDiag.orig_edid_present   = 0U;
        gDiag.orig_edid_w         = 0U;
        gDiag.orig_edid_h         = 0U;
        gDiag.orig_edid_pref_flag = 0U;
    }

    maxMode = physGop->Mode->MaxMode;
    gDiag.gop_mode_count = maxMode;
    gDiag.recorded_modes = 0U;

    for (m = 0U; m < maxMode; ++m) {
        uptr infoSize = 0U;
        gop_mode_info_t *info = 0;
        if (physGop->QueryMode(physGop, m, &infoSize, &info) != EFI_SUCCESS || !info) {
            continue;
        }
        {
            u32 w   = info->HorizontalResolution;
            u32 h   = info->VerticalResolution;
            u32 fmt = info->PixelFormat;
            gBS->FreePool(info);

            if (gDiag.recorded_modes < MAX_DIAG_MODES) {
                u32 idx = gDiag.recorded_modes++;
                gDiag.modes_w[idx] = w;
                gDiag.modes_h[idx] = h;
            }

            if (hasValidOrigEdid) {
                if (w == origW && h == origH && fmt < 3U) {
                    origModeSupported = 1U;
                }
                /* Safety clamp: never advertise a GOP mode larger than monitor native EDID */
                if (w > origW || h > origH) {
                    continue;
                }
            }

            if (w >= 800U && h >= 600U && w <= 4095U && h <= 4095U) {
                u64 area = (u64)w * (u64)h;
                if (fmt < 3U && area > bestArea) {
                    bestArea = area;
                    bestW = w;
                    bestH = h;
                } else if (fmt <= 3U && area > fallbackArea) {
                    fallbackArea = area;
                    fallbackW = w;
                    fallbackH = h;
                }
            }
        }
    }

    if (bestW == 0U) {
        bestW = fallbackW;
        bestH = fallbackH;
    }
    gDiag.best_w = bestW;
    gDiag.best_h = bestH;

    if (!hasValidOrigEdid || !curEdid) {
        gDiag.edid_action = 0U;
        return;
    }

    if (origPref != 0U && origModeSupported != 0U) {
        if (gSavedEdidProto) {
            gSavedEdidProto->SizeOfEdid = gSavedEdidSize;
            gSavedEdidProto->Edid       = gSavedEdidPtr;
            gSavedEdidProto             = 0;
        }
        gDiag.edid_action = 0U;
        return;
    }

    if (bestW == 0U || bestH == 0U) {
        gDiag.edid_action = 0U;
        return;
    }

    BuildSyntheticEdid(gSynthEdidBuf, bestW, bestH);
    if (!gSavedEdidProto) {
        gSavedEdidProto = curEdid;
        gSavedEdidSize  = curEdid->SizeOfEdid;
        gSavedEdidPtr   = curEdid->Edid;
    }
    curEdid->SizeOfEdid = 128U;
    curEdid->Edid       = gSynthEdidBuf;
    gDiag.edid_action   = 2U;
}

static void EFIAPI OnProtocolNotify(void *Event, void *Context)
{
    (void)Event;
    (void)Context;
    SyncEdidToBestGopMode();
}

static void EFIAPI OnReadyToBoot(void *Event, void *Context)
{
    (void)Event;
    (void)Context;
    if (gSavedEdidProto) {
        gSavedEdidProto->SizeOfEdid = gSavedEdidSize;
        gSavedEdidProto->Edid       = gSavedEdidPtr;
        gSavedEdidProto             = 0;
    }
    PublishDiagVar();
}

static efi_status_t EFIAPI BadgingGetImage(
    oem_badging_protocol_t *This,
    u32  *Instance,
    u32  *Format,
    u8  **ImageData,
    uptr *ImageSize,
    u32  *Attribute,
    uptr *CoordinateX,
    uptr *CoordinateY
)
{
    gop_protocol_t *gop = 0;
    u32 screenW = 1024U, screenH = 768U;
    u32 tw, th;
    uptr totalSize;
    u8 *bmp = 0;
    efi_status_t st;

    (void)This;
    if (!Instance || !Format || !ImageData || !ImageSize || !Attribute || !CoordinateX || !CoordinateY) {
        return EFI_INVALID_PARAMETER;
    }
    if (*Instance != 0U) {
        return EFI_NOT_FOUND;
    }

    /* Ensure EDID sync was checked even if GetImage runs before a late notify */
    SyncEdidToBestGopMode();

    if (gBS && gBS->LocateProtocol &&
        gBS->LocateProtocol(&gEfiGraphicsOutputProtocolGuid, 0, (void **)&gop) == EFI_SUCCESS &&
        gop && gop->Mode && gop->Mode->Info) {
        if (gop->Mode->Info->HorizontalResolution != 0U &&
            gop->Mode->Info->VerticalResolution != 0U) {
            screenW = gop->Mode->Info->HorizontalResolution;
            screenH = gop->Mode->Info->VerticalResolution;
        }
    }

    ComputeTargetLogoDims(screenW, screenH, &tw, &th);
    totalSize = (uptr)(54U + 1024U + tw * th);

    if (!gBS || !gBS->AllocatePool) {
        return EFI_LOAD_ERROR;
    }
    st = gBS->AllocatePool(EFI_BOOT_SERVICES_DATA, totalSize, (void **)&bmp);
    if (st != EFI_SUCCESS || !bmp) {
        return EFI_OUT_OF_RESOURCES;
    }

    RenderGrayscaleBmp(bmp, tw, th);

    *Instance    = 1U;
    *Format      = 0U; /* EfiBadgingFormatBMP */
    *ImageData   = bmp;
    *ImageSize   = totalSize;
    *Attribute   = 8U; /* CA_AttributeLogo -> BGRT 38.2% center */
    *CoordinateX = 0U;
    *CoordinateY = 0U;

    gDiag.screen_w = screenW;
    gDiag.screen_h = screenH;
    gDiag.logo_w   = tw;
    gDiag.logo_h   = th;
    gDiag.getimage_calls++;
    PublishDiagVar();

    return EFI_SUCCESS;
}

efi_status_t EFIAPI EfiDriverEntry(void *ImageHandle, system_table_t *SystemTable)
{
    (void)ImageHandle;
    (void)gRelocAnchor;

    if (!SystemTable || !SystemTable->BootServices) {
        return EFI_LOAD_ERROR;
    }
    gBS = SystemTable->BootServices;
    gRT = SystemTable->RuntimeServices;

    ZeroBytes((u8 *)&gDiag, sizeof(gDiag));

    /* 1. Install EFI_OEM_BADGING_PROTOCOL */
    if (gBS->InstallProtocolInterface) {
        gBS->InstallProtocolInterface(
            &gBadgingHandle,
            &gEfiOemBadgingProtocolGuid,
            EFI_NATIVE_INTERFACE,
            &gBadgingProto
        );
    }

    /* 2. Watch GOP and EDID_ACTIVE appearance */
    if (gBS->CreateEvent && gBS->RegisterProtocolNotify) {
        if (gBS->CreateEvent(EVT_NOTIFY_SIGNAL, TPL_CALLBACK, (void *)OnProtocolNotify,
                             0, &gGopNotifyEvent) == EFI_SUCCESS && gGopNotifyEvent) {
            gBS->RegisterProtocolNotify(&gEfiGraphicsOutputProtocolGuid, gGopNotifyEvent, &gGopReg);
        }
        if (gBS->CreateEvent(EVT_NOTIFY_SIGNAL, TPL_CALLBACK, (void *)OnProtocolNotify,
                             0, &gEdidNotifyEvent) == EFI_SUCCESS && gEdidNotifyEvent) {
            gBS->RegisterProtocolNotify(&gEfiEdidActiveProtocolGuid, gEdidNotifyEvent, &gEdidReg);
        }
    }

    /* 3. Restore original EDID pointers & publish volatile diag on ReadyToBoot */
    if (gBS->CreateEventEx) {
        gBS->CreateEventEx(
            EVT_NOTIFY_SIGNAL,
            TPL_CALLBACK,
            (void *)OnReadyToBoot,
            0,
            &gReadyToBootGuid,
            &gReadyToBootEvt
        );
    }

    SyncEdidToBestGopMode();
    return EFI_SUCCESS;
}

#endif /* HOST_TEST */
