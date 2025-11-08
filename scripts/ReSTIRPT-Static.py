import os
import sys
# print python version
print("Python version:", sys.version)

from falcor import *

assets_folder = "D:/Assets/Falcor"

maxDepth = 10
maxSpp = 200000  # -1 mean infinite
# maxSpp = -1

sceneFolder = 'VeachAjar'
sceneName = 'VeachAjar'
sceneFile = '{}/{}.pyscene'.format(sceneFolder, sceneName)
outputDir = '{}/Output/{}'.format(assets_folder, sceneName)
if not os.path.exists(outputDir):
    os.makedirs(outputDir)

refImage = '{}/Refs/VeachAjar.200000.exr'.format(assets_folder)


def render_graph_ReSTIRPT():
    g = RenderGraph("ReSTIRPTPass")

    ReSTIRGIPlusPass = createPass("ReSTIRPTPass", {'samplesPerPixel': 1, 'enableTemporalReuse': False})
    g.addPass(ReSTIRGIPlusPass, "ReSTIRPTPass")
    VBufferRT = createPass("VBufferRT", {'sampleCount': 1, 'useAlphaTest': True})
    g.addPass(VBufferRT, "VBufferRT")
    AccumulatePass = createPass("AccumulatePass", {'enabled': False, 'precisionMode': 'Double'})
    g.addPass(AccumulatePass, "AccumulatePass")
    ToneMapper = createPass("ToneMapper", {'autoExposure': False, 'exposureCompensation': 0.0})
    g.addPass(ToneMapper, "ToneMapper")
    ScreenSpaceReSTIRPass = createPass("ScreenSpaceReSTIRPass")
    g.addPass(ScreenSpaceReSTIRPass, "ScreenSpaceReSTIRPass")
    ErrorMeasurePass = createPass('ErrorMeasurePass', {'IgnoreBackground': False,
                                                       'UseLoadedReference': False,  # means off
                                                       'ReferenceImagePath': refImage
                                                       })
    g.addPass(ErrorMeasurePass, 'ErrorMeasurePass')

    g.addEdge("VBufferRT.vbuffer", "ReSTIRPTPass.vbuffer")
    g.addEdge("VBufferRT.mvec", "ReSTIRPTPass.motionVectors")

    g.addEdge("VBufferRT.vbuffer", "ScreenSpaceReSTIRPass.vbuffer")
    g.addEdge("VBufferRT.mvec", "ScreenSpaceReSTIRPass.motionVectors")
    g.addEdge("ScreenSpaceReSTIRPass.color", "ReSTIRPTPass.directLighting")
    g.addEdge("ReSTIRPTPass.color", "AccumulatePass.input")
    g.addEdge("AccumulatePass.output", "ToneMapper.src")

    g.addEdge("AccumulatePass.output", "ErrorMeasurePass.Source")

    g.markOutput("ToneMapper.dst")
    g.markOutput("AccumulatePass.output")
    g.markOutput("ErrorMeasurePass.Output")

    return g


try:
    m.resizeSwapChain(1280, 720)

    graph_ReSTIRPT = render_graph_ReSTIRPT()
    m.addGraph(graph_ReSTIRPT)
    m.loadScene("{}/{}".format(assets_folder, sceneFile))
except NameError:
    None
