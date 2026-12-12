# Meteor — 躲陨石，吃星星

一个 800×600 的街机小游戏：飞船在星空里躲陨石、捡星星，星星越大分越高。
**它是 STARBOOM 的前身** —— 后来那版（4,333 行）加了粒子池、音效生成、权重 AI 和双人模式，
这一版只有最核心的三件事：移动、碰撞、循环。

## 玩法

方向键移动，碰到陨石就结束，吃星星加分（基础 5 分 + 星星半径）。
结束后按 `空格` 重开。

## 运行

```bash
pip install -r requirements.txt
python main.py          # 或 python -m meteor
```

## 结构

```
meteor/
  config.py    窗口、配色、难度参数（改这里调手感）
  physics.py   碰撞与算分 —— 纯函数，不 import pygame
  entities.py  玩家 / 陨石 / 星星
  game.py      游戏循环
tests/test_physics.py  碰撞、算分、clamp
```

把 `physics.py` 单独抽出来，是为了让"圆和圆有没有撞上"这类判断能脱离窗口做测试；
`entities.py` 只负责怎么画。

## 测试

```bash
python -m unittest discover -s tests
```

## 打包

```bash
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --icon icon.ico main.py
```

## 与原版的差别

- 重启从 `self.__init__()` 的递归调用改成明确的 `reset()`
- 背景星点固定种子生成，不再每帧随机（原来会闪）
- 陨石出屏后清空尾迹，不然重生的陨石会拖一条跨屏的线
- 第一版（`陨石.py`，玩家速度 7）没有保留，这是调过手感之后的第二版

## License

MIT
