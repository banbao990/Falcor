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

