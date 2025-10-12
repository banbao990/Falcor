/***************************************************************************
 # Copyright (c) 2015-21, NVIDIA CORPORATION. All rights reserved.
 #
 # NVIDIA CORPORATION and its licensors retain all intellectual property
 # and proprietary rights in and to this software, related documentation
 # and any modifications thereto.  Any use, reproduction, disclosure or
 # distribution of this software and related documentation without an express
 # license agreement from NVIDIA CORPORATION is strictly prohibited.
 **************************************************************************/
#pragma once
#include "Falcor.h"
#include "RenderGraph/RenderPassHelpers.h"
#include "ScreenSpaceReSTIR.h"

using namespace Falcor;

/** Direct illumination using screen-space ReSTIR.

    This is similar to the SpatiotemporalReservoirResampling pass but uses the
    ScreenSpaceReSTIR module and serves as an example of how to integrate it.
*/
class ScreenSpaceReSTIRPass : public RenderPass
{
public:
    FALCOR_PLUGIN_CLASS(ScreenSpaceReSTIRPass, "ScreenSpaceReSTIRPass", "Standalone pass for direct lighting with screen-space ReSTIR.");

    static ref<ScreenSpaceReSTIRPass> create(ref<Device> pDevice, const Properties& props)
    {
        return make_ref<ScreenSpaceReSTIRPass>(pDevice, props);
    }

    ScreenSpaceReSTIRPass(ref<Device> pDevice, const Properties& props);
    virtual void renderUI(Gui::Widgets& widget) override;
    virtual void execute(RenderContext* pRenderContext, const RenderData& renderData) override;
    virtual Properties getProperties() const override;
    virtual void setScene(RenderContext* pRenderContext, const ref<Scene>& pScene) override;

    virtual RenderPassReflection reflect(const CompileData& compileData) override;
    virtual void compile(RenderContext* pRenderContext, const CompileData& compileData) override;

    virtual bool onMouseEvent(const MouseEvent& mouseEvent) override;
    virtual bool onKeyEvent(const KeyboardEvent& keyEvent) override { return false; }

private:
    virtual void parseProperties(const Properties& props);

    void prepareSurfaceData(RenderContext* pRenderContext, const ref<Texture>& pVBuffer, int instanceID);
    void finalShading(RenderContext* pRenderContext, const ref<Texture>& pVBuffer, const RenderData& renderData, int instanceID);

    // Internal state
    ref<Scene> mpScene;
    ref<SampleGenerator> mpSampleGenerator;
    std::vector<ref<ScreenSpaceReSTIR>> mpScreenSpaceReSTIR;
    ScreenSpaceReSTIR::Options mOptions;
    bool mOptionsChanged = false;
    uint2 mFrameDim = uint2(0);
    int32_t mFrameCount = 0;
    bool mGBufferAdjustShadingNormals = false;

    ref<ComputePass> mpPrepareSurfaceData;
    ref<ComputePass> mpFinalShading;

    int mNumReSTIRInstances = 1;
    bool mNeedRecreateReSTIRInstances = false;
};
