/***************************************************************************
 # Copyright (c) 2015-21, NVIDIA CORPORATION. All rights reserved.
 #
 # NVIDIA CORPORATION and its licensors retain all intellectual property
 # and proprietary rights in and to this software, related documentation
 # and any modifications thereto.  Any use, reproduction, disclosure or
 # distribution of this software and related documentation without an express
 # license agreement from NVIDIA CORPORATION is strictly prohibited.
 **************************************************************************/
import LoadShadingData;
import Utils.Color.ColorHelpers;
import ScreenSpaceReSTIR;

/** Prepares ReSTIR surface data.
 */
struct PrepareSurfaceData
{
    Texture2D<PackedHitInfo> vbuffer;

    ScreenSpaceReSTIR screenSpaceReSTIR;

    uint2 frameDim;

    void execute(uint2 pixel)
    {
        if (any(pixel >= frameDim))
            return;

        ShadingData sd;
        if (loadShadingData(pixel, frameDim, gScene.camera, vbuffer, sd))
        {
            float depth = distance(gScene.camera.getPosition(), sd.posW);

            // Create material instance and query its properties.
            let lod = ExplicitLodTextureSampler(0.f); // TODO: Implement texture level-of-detail.
            let hints = getMaterialInstanceHints();
            let mi = gScene.materials.getMaterialInstance(sd, lod, hints);
            let bsdfProperties = mi.getProperties(sd);

            float diffuseWeight = luminance(bsdfProperties.diffuseReflectionAlbedo);   // only use reflectance
            float specularWeight = luminance(bsdfProperties.specularReflectionAlbedo); // only use reflectance
            screenSpaceReSTIR.setSurfaceData(
                pixel,
                sd.computeRayOrigin(),
                depth,
                bsdfProperties.guideNormal,
                sd.faceN,
                diffuseWeight,
                specularWeight,
                bsdfProperties.roughness
            );
        }
        else
        {
            screenSpaceReSTIR.setInvalidSurfaceData(pixel);
        }
    }
};

cbuffer CB
{
    PrepareSurfaceData gPrepareSurfaceData;
};

[numthreads(16, 16, 1)]
void main(uint3 dispatchThreadId: SV_DispatchThreadID)
{
    gPrepareSurfaceData.execute(dispatchThreadId.xy);
}
