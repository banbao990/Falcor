add_plugin(ScreenSpaceReSTIRPass)

target_sources(ScreenSpaceReSTIRPass PRIVATE
    EvalContext.slang
    EvaluateFinalSamples.cs.slang
    FinalSample.slang
    GenerateLightTiles.cs.slang
    GIClearReservoirs.cs.slang
    GIResampling.cs.slang
    GIReservoir.slang
    InitialResampling.cs.slang
    Lights.slang
    LightSample.slang
    LocalEmissiveTriangle.slang
    Params.slang
    ReflectTypes.cs.slang
    Resampling.slang
    Reservoir.slang
    ScreenSpaceReSTIR.cpp
    ScreenSpaceReSTIR.h
    ScreenSpaceReSTIR.slang
    SpatialResampling.cs.slang
    SurfaceData.slang
    TemporalResampling.cs.slang
    UpdateEmissiveTriangles.cs.slang

    FinalShading.cs.slang
    LoadShadingData.slang
    PrepareSurfaceData.cs.slang
    ScreenSpaceReSTIRPass.cpp
    ScreenSpaceReSTIRPass.h
)

target_copy_shaders(ScreenSpaceReSTIRPass RenderPasses/ScreenSpaceReSTIRPass)

target_source_group(ScreenSpaceReSTIRPass "RenderPasses")
