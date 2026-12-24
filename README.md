# 莱茵生命调查员合集 · 0.5.23

塞雷娅、赫默、麦哲伦、缪尔赛思、伊芙利特。详见[调查员介绍](src/rhine/莱茵生命调查员合集介绍.md)。

## Arkham Build 组牌

在 [Arkham Build](https://arkham.build/) 的自制内容中导入 [build.json](https://raw.githubusercontent.com/Dikei3333333/ahlcg-arknights-homebrew/main/json/build.json)。一个文件包含五名调查员及其专属牌和弱点。与旧版单人包共用部分卡号，请避免同时启用。麦哲伦套组的 B 面随 A 面翻转，钙质化绑定于盾牌，均无需单独加入牌库。

图片链接指向本仓库 main 分支的 [assets/rhine](assets/rhine)。将三个目录放在仓库根目录，换仓库或分支时同步替换 JSON 中的图片地址。伊芙利特的额外选牌范围通过中英文卡文匹配，翻译差异和定制卡可能影响筛选，请以卡背为准。

## ArkhamUI 实现

[src/rhine](src/rhine) 包含完整的卡牌规则 manifest.json、文本资源和打包脚本。使用 Python 3 在仓库根目录执行以下命令，输出文件需使用新路径。

```sh
python src/rhine/pack.py rhine-0.5.23.zip
```

脚本将卡图映射到包内 art 目录。构筑文件供组牌网站使用，不随游戏包安装。

## 🙏 致谢 (Credits)
*   **游戏机制与框架**：Fantasy Flight Games (FFG) - 《诡镇奇谈：卡牌版》
*   **角色与美术**：鹰角网络 (Hypergryph) - 《明日方舟》
*   **测试与灵感**：所有热爱桌游与方舟的玩家（以及大肥鱼！）

## BUG提交
*   issues里有置顶bug楼，如果你看见了可以去那里提交

## ⚠️ 版权与免责声明 (Disclaimer)
本项目为**纯非盈利性质**的玩家同人创作（Fan-made content）。
《诡镇奇谈》相关版权归 Fantasy Flight Games 所有；《明日方舟》相关版权归鹰角网络所有。请勿将本项目的任何内容用于商业用途。如涉及侵权，请联系删除。
