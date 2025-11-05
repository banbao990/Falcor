/***************************************************************************
 # Copyright (c) 2022, Daqi Lin.  All rights reserved.
 **************************************************************************/
import Params;
import Shift;
import Scene.HitInfo;
import PathReservoir;
import PathTracer;
import Scene.Scene;
import Utils.Debug.PixelDebug;
import Rendering.Utils.PixelStats;
import Utils.Sampling.TinyUniformSampleGenerator;
import Utils.Math.Ray;
import Utils.Math.MathHelpers;
import LoadShadingData;

// if we don't use PathSamplingMode::PathReuse, this pass is used for computing contribution MIS weights

/** TODO.
 */
struct PathReusePass
{
    static const uint kNeighborOffsetCount = NEIGHBOR_OFFSET_COUNT;
    static const uint kNeighborOffsetMask = kNeighborOffsetCount - 1;

    // Resources
    RestirPathTracerParams params; ///< Runtime parameters.

    Texture2D<PackedHitInfo> vbuffer; ///< Fullscreen V-buffer for the primary hits.

    RWTexture2D<float4> outputColor;                  ///< Output resolved color.
    StructuredBuffer<PathReservoir> outputReservoirs; ///< New per-pixel paths.
    RWStructuredBuffer<PathReuseMISWeight> misWeightBuffer;

    StructuredBuffer<PixelReconnectionData> reconnectionDataBuffer;
    ByteAddressBuffer nRooksPattern;

    int gNumSpatialRounds;
    uint gSpatialReusePattern;
    bool gIsLastRound;

    bool isValidPackedHitInfo(PackedHitInfo packed) { return packed.x != 0; }

    bool isValidScreenRegion(int2 pixel) { return all(pixel >= 0 && pixel < params.frameDim); }

    int getNeighborCount() { return 16; }

    int2 getPathReuseNextNeighborPixel(int4 NRookQuery, int2 pixel, int i)
    {
        //
        if (PathReusePattern(gSpatialReusePattern) == PathReusePattern::Block)
        {
            int2 block = pixel / 4;
            return 4 * block + int2(i % 4, i / 4);
        }
        else
        {
            // fetch neighbors
            int groupId = NRookQuery.z;
            uint2 words = nRooksPattern.Load2(NRookQuery.w * 256 + groupId * 8);
            int rowId = (words[i / 8] >> (4 * (i % 8))) & 0xF;
            return int2(i, rowId) - NRookQuery.xy + pixel;
        }
    }

    /** Entry point for merge pass.
        \param[in] pixel Pixel coordinates.
    */
    void execute(const uint2 _pixel)
    {
        const uint2 pixel = _pixel;

        if (any(pixel >= params.frameDim))
            return;

        printSetPixel(pixel);
        logSetPixel(pixel);
    }
};

cbuffer CB
{
    PathReusePass gPathReusePass;
}

[numthreads(16, 16, 1)]
void main(uint3 dispatchThreadId: SV_DispatchThreadID)
{
    gPathReusePass.execute(dispatchThreadId.xy);
}
