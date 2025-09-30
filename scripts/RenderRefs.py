import os
import sys
# print python version
print("Python version:", sys.version)

from falcor import *

assets_folder = "D:/Assets/Falcor"

maxDepth = 10
maxSpp = 200000  # -1 mean infinite
# maxSpp = -1

sceneName = 'VeachAjar'
sceneFile = 'VeachAjar/{}.pyscene'.format(sceneName)
outputDir = '{}/Output/{}'.format(assets_folder, sceneName)
if not os.path.exists(outputDir):
    os.makedirs(outputDir)


def render_graph_PathTracer():
    g = RenderGraph("PathTracer")
    PathTracer = createPass("PathTracer", {'samplesPerPixel': 1})
    g.addPass(PathTracer, "PathTracer")
    VBufferRT = createPass("VBufferRT", {'samplePattern': 'Stratified', 'sampleCount': 16, 'useAlphaTest': True})
    g.addPass(VBufferRT, "VBufferRT")
    AccumulatePass = createPass("AccumulatePass", {'enabled': True, 'precisionMode': 'Single'})
    g.addPass(AccumulatePass, "AccumulatePass")
    ToneMapper = createPass("ToneMapper", {'autoExposure': False, 'exposureCompensation': 0.0})
    g.addPass(ToneMapper, "ToneMapper")
    g.addEdge("VBufferRT.vbuffer", "PathTracer.vbuffer")
    g.addEdge("PathTracer.color", "AccumulatePass.input")
    g.addEdge("AccumulatePass.output", "ToneMapper.src")
    g.markOutput("ToneMapper.dst")
    return g


PathTracer = render_graph_PathTracer()
try:
    m.addGraph(PathTracer)
    m.resizeSwapChain(1280, 720)
    m.loadScene("{}/{}".format(assets_folder, sceneFile))

    if maxSpp > 0:
        m.clock.exitFrame = maxSpp + 1
        m.frameCapture.outputDir = outputDir
        m.frameCapture.baseFilename = sceneName

        saveInterval = 5000
        frameCount = (maxSpp + saveInterval - 1) // saveInterval
        savedFrames = [i + saveInterval for i in range(0, frameCount * saveInterval, saveInterval)]
        # print(savedFrames)
        m.frameCapture.addFrames(m.activeGraph, savedFrames)

except NameError:
    None
