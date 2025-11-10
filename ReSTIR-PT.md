# ReSTIR PT

+ 我们将 ReSTIR PT 从 Falcor 4.4 移植到了 Falcor 8.0
  + 原始代码：https://github.com/DQLin/ReSTIR_PT
+ 进行了如下修改
  + 删除了 `BPR` 相关代码
  + 只支持 Triangle Mesh
  + 只支持 mi.eval() 不消耗随机数的材质
  + **`kSeparatePathBSDF` 始终设置为 false**【删除了这个变量】
  + **`kUseBSDFSampling`  始终设置为 true**【删除了这个变量】
+ 代码整体没有修改逻辑，就是把一些材质相关、框架相关的代码修改了下，看上去效果没啥大问题



# 其他

## 测试

+ `UnitTest.cpp` 里面有几个 4G Buffer 操作在 RTX 3080 上没法通过测试，将其关了
  + vulkan-sdk-1.3.275.0
+ DX 一堆报错，直接关了【`WaveFirstLane()` 等函数】



## 功能

+ 加入了 [GPUPrinting](https://github.com/shader-slang/slang/tree/master/examples/gpu-printing)
  + 优化了下 IO
+ 截图导出的图片加载有问题，好像是 `Half/Float` 的设置问题
  + 现在修改为不压缩
