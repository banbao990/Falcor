import torch
import falcor
import random
import os
import time

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))


def main():
    # 720p window
    width = 1280
    height = 720

    # Create testbed
    testbed = falcor.Testbed(create_window=True, width=width, height=height)
    render_graph = testbed.create_render_graph("TestPythonMiniPT")

    # will add the pass to the graph by default
    AccumulatePass = render_graph.createPass("AccumulatePass", "AccumulatePass", {'enabled': False, 'precisionMode': 'Single'})
    ToneMapper = render_graph.createPass("ToneMapper", "ToneMapper", {'autoExposure': False, 'exposureCompensation': 0.0})
    MinimalPathTracer = render_graph.createPass("MinimalPathTracer", "MinimalPathTracer", {'maxBounces': 3})
    VBufferRT = render_graph.createPass("VBufferRT", "VBufferRT", {'samplePattern': 'Stratified', 'sampleCount': 16})

    # print(AccumulatePass)
    # print(ToneMapper)
    # print(MinimalPathTracer)
    # print(VBufferRT)

    render_graph.addEdge("AccumulatePass.output", "ToneMapper.src")
    render_graph.addEdge("VBufferRT.vbuffer", "MinimalPathTracer.vbuffer")
    render_graph.addEdge("VBufferRT.viewW", "MinimalPathTracer.viewW")
    render_graph.addEdge("MinimalPathTracer.color", "AccumulatePass.input")

    render_graph.markOutput("ToneMapper.dst")

    testbed.render_graph = render_graph

    # scene
    testbed.load_scene("D:/Assets/Falcor/VeachAjar/VeachAjar.pyscene")

    test_cooperative = True
    if test_cooperative:
        # Create torch CUDA device
        print("Creating CUDA device")
        if not torch.cuda.is_available():
            raise RuntimeError("CUDA not available")
        device = torch.device("cuda:0")
        torch.set_default_dtype(torch.float32)

        # Create tensor
        data = torch.stack((
            torch.linspace(0, 1, width, device=device).unsqueeze(0).expand(height, width),
            torch.linspace(0, 1, height, device=device).unsqueeze(1).expand(height, width),
            torch.zeros((height, width), device=device)
        ), dim=-1)

    if test_cooperative:
        while not testbed.should_close:
            # update pytorch texture
            data = torch.roll(data, shifts=1, dims=1)
            MinimalPathTracer.update_texture_from_pytorch(data, falcor.uint3(height, width, 3))
            testbed.frame()
    else:
        while not testbed.should_close:
            testbed.frame()


if __name__ == "__main__":
    main()
