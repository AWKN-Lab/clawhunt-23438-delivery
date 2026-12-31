# 写实女性角色｜Blender 原生 GT

写实女性角色，中等复杂度。头发盘起，穿针织上衣、长裤与短靴。工程采用 Blender 5.0.0 原生结构，在第 1 帧定格站姿；场景时间范围 1–1。没有连续动画、物理模拟缓存或 Geometry Nodes 几何节点；有完整骨架、权重、驱动、形态键和可编辑材质节点。打开后按小键盘 0 退出相机视图，再绕角色观察。

本工程文件 SHA-256：`404be9d771a2ac5c655d36ba6c070598af085afa890fd89364ff9931d9bcd2a2`，14,028,152 字节。下表列出完整交付目录及各文件用途；附件最终以同版 MANIFEST.sha256 为准。

## 文件清单

| 文件 | 内容 |
|---|---|
| 写实女性角色.blend | 可编辑原生工程，Blender 5.0.0 |
| README.md | 工程、参数及验收说明 |
| RIGHTS.md | 来源与买方授权 |
| verifier-task.md | 头部转角 +15° 的可验证任务 |
| check_gt.py | 原生工程与随附文档检查 |
| screenshots/01-full.png | 站姿全身，核头到鞋的轮廓 |
| screenshots/02-neutral.png | 头面初始方向，对照第4张 |
| screenshots/03-knit.png | 手、袖口、针织下摆、裤装 |
| screenshots/04-turn.png | 同机位头部 +15° 对照 |
| screenshots/05-back.png | 后侧全身和服装轮廓 |
| MANIFEST.sha256 | 逐文件 SHA-256、尺寸与相对路径 |

## 参数与复位

大纲视图选择骨架 `Controls`，对象属性 → 自定义属性。在默认相机 01-full 或 02-neutral 上修改，建议另存工作副本。输入以下初值可复位；各参数只在规定范围内使用。

| 属性 | 最小 | 初始值 | 最大 | 单位 | 实际联动 |
|---|---:|---:|---:|---|---|
| Turn_deg | -20 | 0 | 20 | 度 | Head 局部旋转，双眼、发髻、耳饰跟转，躯干、裤及鞋固定 |
| Wool_roughness | 0.25 | 0.56 | 0.85 | 无量纲 | Wool Principled BSDF 粗糙度 |
| Trouser_press | 0 | 0.86 | 1 | 无量纲 | Press and knee break 形态键，裤缝和膝部折痕 |
| Pocket_depth | 0 | 0.95 | 1 | 无量纲 | Pocket welts and centre fly 形态键，口袋、后嵌线及门襟 |

04-turn 相机含 +15° 比较预设，仅用于观察第 4 张图所示方向。在 01-full 或 02-neutral 执行手动任务，勿叠加预设；05-back 回到初始设置。以实际原生值和几何变化作判定，不凭相机或截图代替参数操作。

## 编辑与资源

- Controls 骨架49根，可分别选择头、脊柱、上臂、前臂、掌指、髋膝足。原生顶点组和骨骼权重保留。可见手为 PalmSkin1 和 PalmSkin-1，隐藏原分件手指用于编辑来源，避免叠显。
- 41个网格对象（含隐藏编辑源、地面），基础网格对象顶点数合计314,588；模型、鞋服、附件独立可选。80个修改器：ARMATURE 40、SUBSURF 29、SOLIDIFY 11。
- 约束、驱动、原生形态键保留。1条骨骼限转约束（Head LIMIT_ROTATION）、5条驱动、19个使用中的材质。节点组 Merino | microfibre 为 ShaderNodeTree，非几何节点组。材质采用 Principled BSDF 和程序化纹理；原生清单 images=[]，无需要随工程复制的外部贴图或链接库。
- 默认 Cycles 1344×768、100%分辨率、40采样；01-full、02-neutral、03-knit、04-turn、05-back 五台相机及四盏灯预置。仅定格无时间动画，不附 MP4。
- 在默认站姿及已验证的范围内查看衣袖、裤脚、足底和手。更大幅度自行摆放关节时，应复查穿插、衣袖和地面接触，不能将有限测试推广为任意姿态无穿模。

## 核对方法与实测

比例与数据设定日期 2026-12-23 CST；D5 本次回读为 2026-12-31，Blender 5.0.0。场景对象 68 个（文件内对象 68 个），可渲染 56 个；统计含相机、灯光、隐藏编辑源。

历史同版原生探针记录：`Turn_deg=0→15→0`，头部几何变化并复位；Boot1、Trousers、Pullover 固定见证值三次一致。部分和全部驱动静音反例均触发 FAIL parameters。已存的原生探针成功三项：PASS objects、PASS parameters、PASS packed-resources（退出码0）。随包完整检查器还验证文档字段，交付前必须在解压出的完整目录重新运行。相机和灯光保留，实际源件未 Apply。

```sh
blender -b 写实女性角色.blend --python check_gt.py
```

预期：退出码0，依次输出 PASS objects、PASS parameters、PASS packed-resources。若出现 FAIL documents、其他 FAIL 或资源缺失，先排查文档和文件是否齐全。答题保存后关闭重新打开 `answer.blend`，头部局部 Y 欧拉角增量 +15°（误差≤0.05°），原生权重与附属物跟随。详见 verifier-task.md。原始工程不覆盖，复位后另存副本。

## 场景对象清单

| 对象 | 类型 | 显示状态 | 基础顶点 / 顶点组 | 原生修改器 |
|---|---|---|---:|---|
| 01-full | CAMERA | 视图可见 / 允许渲染 | 0 / 0 | — |
| 02-neutral | CAMERA | 视图可见 / 允许渲染 | 0 / 0 | — |
| 03-knit | CAMERA | 视图可见 / 允许渲染 | 0 / 0 | — |
| 04-turn | CAMERA | 视图可见 / 允许渲染 | 0 / 0 | — |
| 05-back | CAMERA | 视图可见 / 允许渲染 | 0 / 0 | — |
| Apron \| saddle stitch | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Apron \| saddle stitch.001 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Apron \| seam | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Apron \| seam.001 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Area | LIGHT | 视图可见 / 允许渲染 | 0 / 0 | — |
| Area.001 | LIGHT | 视图可见 / 允许渲染 | 0 / 0 | — |
| Area.002 | LIGHT | 视图可见 / 允许渲染 | 0 / 0 | — |
| Boot-1 | MESH | 视图可见 / 允许渲染 | 192 / 1 | ARMATURE, SUBSURF |
| Boot1 | MESH | 视图可见 / 允许渲染 | 192 / 1 | ARMATURE, SUBSURF |
| Brows | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Brows.001 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Controls | ARMATURE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Cuff | MESH | 视图可见 / 允许渲染 | 2080 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Cuff.001 | MESH | 视图可见 / 允许渲染 | 2080 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Ear | MESH | 视图可见 / 允许渲染 | 352 / 1 | ARMATURE, SUBSURF |
| Ear.001 | MESH | 视图可见 / 允许渲染 | 352 / 1 | ARMATURE, SUBSURF |
| Eye | MESH | 视图可见 / 允许渲染 | 11664 / 1 | ARMATURE |
| Eye.001 | MESH | 视图可见 / 允许渲染 | 11664 / 1 | ARMATURE |
| Finger-1 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger-1.001 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger-1.002 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger-1.003 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger1 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger1.001 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger1.002 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Finger1.003 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Hair | MESH | 视图可见 / 允许渲染 | 17520 / 1 | ARMATURE |
| Hairline \| fine growth | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Head | MESH | 视图可见 / 允许渲染 | 111287 / 2 | ARMATURE |
| Helix | MESH | 视图可见 / 允许渲染 | 4225 / 1 | ARMATURE |
| Helix.001 | MESH | 视图可见 / 允许渲染 | 4225 / 1 | ARMATURE |
| Hem rib | MESH | 视图可见 / 允许渲染 | 6720 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Hoop | MESH | 视图可见 / 允许渲染 | 352 / 1 | ARMATURE, SUBSURF |
| Hoop.001 | MESH | 视图可见 / 允许渲染 | 352 / 1 | ARMATURE, SUBSURF |
| Iris | MESH | 视图可见 / 允许渲染 | 5904 / 1 | ARMATURE |
| Iris.001 | MESH | 视图可见 / 允许渲染 | 5904 / 1 | ARMATURE |
| Knot | MESH | 视图可见 / 允许渲染 | 3280 / 1 | ARMATURE |
| Lashes | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Lashes.001 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Lashes.002 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Lashes.003 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Neck rib | MESH | 视图可见 / 允许渲染 | 1440 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Outsole | MESH | 视图可见 / 允许渲染 | 448 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Outsole.001 | MESH | 视图可见 / 允许渲染 | 448 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Palm-1 | MESH | 视图隐藏 / 渲染隐藏 | 264 / 1 | ARMATURE, SUBSURF |
| Palm1 | MESH | 视图隐藏 / 渲染隐藏 | 264 / 1 | ARMATURE, SUBSURF |
| PalmSkin-1 | MESH | 视图可见 / 允许渲染 | 36432 / 17 | ARMATURE |
| PalmSkin1 | MESH | 视图可见 / 允许渲染 | 37978 / 17 | ARMATURE |
| Plane | MESH | 视图可见 / 允许渲染 | 4 / 0 | — |
| Portrait bounce | LIGHT | 视图可见 / 允许渲染 | 0 / 0 | — |
| Pullover | MESH | 视图可见 / 允许渲染 | 6270 / 9 | ARMATURE, SUBSURF, SOLIDIFY |
| Rib collar | MESH | 视图可见 / 允许渲染 | 128 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Swept | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Swept.001 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Swept.002 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Thumb | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Thumb.001 | MESH | 视图隐藏 / 渲染隐藏 | 456 / 3 | ARMATURE, SUBSURF |
| Trousers | MESH | 视图可见 / 允许渲染 | 37239 / 5 | ARMATURE, SUBSURF, SOLIDIFY |
| Twist | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Twist.001 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Twist.002 | CURVE | 视图可见 / 允许渲染 | 0 / 0 | — |
| Welt | MESH | 视图可见 / 允许渲染 | 384 / 1 | ARMATURE, SUBSURF, SOLIDIFY |
| Welt.001 | MESH | 视图可见 / 允许渲染 | 384 / 1 | ARMATURE, SUBSURF, SOLIDIFY |

### 原生材质

Brass、Chestnut、Chestnut | welt yarn、Espresso、Ground、Iris | chestnut、Lashes、Leather、Merino rib、Nail bed | satin、Natural brow、Porcelain sclera、Skin、Skin | face、Stacked sole、Twill、Vamp | bound edge、Welt、Wool

来源、用途和授权范围以 RIGHTS.md 为准。
