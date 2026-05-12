# Claude Buddy Pet

一个基于 Python + Pygame 的**桌面宠物浮窗应用**，具有养成、收集、性格和状态监控四大系统。

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Pygame](https://img.shields.io/badge/Pygame-2.5+-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

## 功能特性

### 四大核心系统

| 系统 | 描述 |
|------|------|
| **养成系统** | 经验升级、能量衰减、属性成长 |
| **收集系统** | 18种像素宠物、5种稀有度、闪光变异 |
| **性格系统** | 8种性格模板、场景对话触发 |
| **状态监控** | 监控Claude Coding状态、用户活动 |

### 像素精灵

- **32x32** 像素艺术渲染
- **2x缩放** = 64x64 显示
- 支持动画状态：idle / thinking / celebrating / hungry / sleeping / talking
- 支持眼睛样式、帽子装饰、闪光变异

### 宠物种类

```
普通: duck, goose, cat, penguin, turtle, snail, axolotl, capybara, rabbit, ghost, blob, chonk
稀有: octopus, owl
史诗: dragon, cactus, robot, mushroom
```

### 稀有度

| 稀有度 | 概率 | 颜色 |
|--------|------|------|
| Common | 60% | 灰色 |
| Uncommon | 25% | 绿色 |
| Rare | 10% | 蓝色 |
| Epic | 4% | 紫色 |
| Legendary | 1% | 金色 |

## 安装

```bash
pip install -r requirements.txt
```

## 运行

```bash
python main.py
```

## 项目结构

```
claude-buddy-pet/
├── main.py              # 入口文件
├── requirements.txt     # 依赖
├── core/                # 核心引擎
│   ├── engine.py        # PetEngine 主循环
│   ├── config.py        # JSON 配置管理
│   └── event_bus.py     # 事件总线
├── buddy/               # 宠物系统
│   ├── factory.py       # 确定性生成工厂
│   ├── species.py       # 物种/稀有度常量
│   ├── types.py         # 数据类型定义
│   └── prng.py         # 伪随机数生成
├── growth/             # 养成系统
│   ├── system.py       # 经验/等级/能量
│   └── formulas.py     # 数学公式
├── personality/        # 性格系统
│   ├── engine.py       # 性格判定
│   ├── templates.py    # 性格模板
│   └── dialogue.py     # 对话库
├── render/             # 渲染系统
│   ├── sprite_renderer.py  # 精灵渲染器
│   ├── animation.py    # 动画控制器
│   ├── particles.py    # 粒子效果
│   ├── effects.py      # 光效渲染
│   └── pixel_data/     # 像素数据 (18种宠物)
├── monitor/            # 监控系统
│   ├── claude_monitor.py  # Claude状态监控
│   └── activity.py     # 用户活动检测
├── ui/                 # UI组件
│   ├── pet_window.py   # 透明置顶浮窗
│   ├── status_bar.py   # 状态栏
│   ├── speech_bubble.py # 对话气泡
│   ├── context_menu.py # 右键菜单
│   ├── stats_panel.py  # 属性面板
│   └── collection.py   # 宠物图鉴
├── persistence/        # 持久化
│   ├── database.py     # SQLite 操作
│   └── save_manager.py # 存档管理
└── tests/             # 测试
```

## 代码审查要点

本项目经过以下审查和修复：

1. **像素数据修复** - 所有18种宠物像素数据已验证，32x32精确尺寸
2. **渲染容错机制** - 像素数据加载失败时自动回退
3. **动画控制器修复** - 修复了 delta time 累积导致的帧率问题
4. **懒加载模式** - 像素数据懒加载 + 错误处理
5. **52个测试用例** - 全量测试无回归通过

## 操作说明

- **左键点击** - 抚摸宠物，获得经验值
- **右键点击** - 打开上下文菜单
- **拖动窗口** - 移动宠物位置

### 菜单选项

- 查看状态 - 显示宠物详细属性
- 喂食 - 恢复宠物能量
- 和我说话 - 触发对话
- 宠物图鉴 - 查看已发现宠物
- 重新孵化 - 重新随机生成宠物

## 技术实现

- **透明窗口**: Win32 API (`WS_EX_LAYERED` + `LWA_COLORKEY`)
- **置顶显示**: `SetWindowPos` + `HWND_TOPMOST`
- **持久化**: SQLite3 数据库
- **事件驱动**: 自定义 EventBus

## License

MIT License
