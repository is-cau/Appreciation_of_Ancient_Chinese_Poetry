# 诗语

离线古诗词抽签应用，无需网络即可随机抽取古诗词名句。

## 功能简介

- 随机抽取古诗词名句，感受中华诗词之美
- 完全离线可用，无需联网
- 收录丰富诗词数据，涵盖唐宋名家
- 简洁优雅的 Material Design 界面

## 技术栈

- **框架**: Flutter 3.x + Dart
- **状态管理**: Riverpod
- **路由**: GoRouter
- **本地存储**: SharedPreferences + 本地 JSON 数据

## 快速开始

### 环境要求

- Flutter SDK >= 3.10
- Dart >= 3.10
- Android Studio 或 Xcode（用于打包）

### 运行项目

```bash
# 安装依赖
flutter pub get

# 运行开发版本
flutter run

# 打包 Android APK（通用手机 release 版本）
flutter build apk --release

# 打包 iOS（需在 macOS 环境下）
flutter build ios --release
```

## 项目结构

```
lib/
├── features/          # 功能模块
├── shared/            # 共享模型与工具
└── main.dart          # 应用入口
assets/
└── data/              # 诗词数据文件
```

## 许可

本项目仅供个人学习与欣赏使用。诗词数据来源于公开的古诗词资源。
