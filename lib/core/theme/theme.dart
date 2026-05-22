import 'package:flutter/material.dart';

class GuFengColors {
  // 宣纸 - 更暖、更柔和的米黄
  static const Color paper = Color(0xFFF7F0E1);
  static const Color paperDark = Color(0xFFEEE4CE);
  // 墨色 - 不用纯黑，用深棕墨
  static const Color ink = Color(0xFF3D332A);
  static const Color inkLight = Color(0xFF7A6B5C);
  // 胭脂 - 柔和的朱砂(降饱和度)
  static const Color cinnabar = Color(0xFFA85A5A);
  static const Color cinnabarLight = Color(0xFFC68080);
  static const Color cinnabarSoft = Color(0xFFD9A3A3);
  // 黛蓝 - 偏灰的蓝
  static const Color indigo = Color(0xFF5C7591);
  // 翠竹 - 柔绿
  static const Color bamboo = Color(0xFF8A9B6E);
  // 鎏金 - 暖金
  static const Color gold = Color(0xFFC2A86F);
  static const Color shadow = Color(0x14000000);
  static const Color shadowSoft = Color(0x08000000);

  // Dark mode - 夜宣纸(偏暖的深棕黑)
  static const Color paperNight = Color(0xFF24201A);
  static const Color paperNightLight = Color(0xFF302A22);
  static const Color inkNight = Color(0xFFEDE2C9);
  static const Color inkNightLight = Color(0xFFB8AC92);
}

/// 古风空间体系：呼吸感的关键
class GuFengSpacing {
  static const double xs = 4;
  static const double sm = 8;
  static const double md = 16;
  static const double lg = 24;
  static const double xl = 32;
  static const double xxl = 48;

  // 卡片内边距
  static const EdgeInsets cardPadding = EdgeInsets.all(22);
  // 页面边距
  static const EdgeInsets pageHorizontal = EdgeInsets.symmetric(horizontal: 24);
  // 区块间距
  static const double sectionGap = 32;
  // 内段落间距
  static const double paragraphGap = 14;
}

/// 古风阴影
class GuFengShadow {
  static const List<BoxShadow> soft = [
    BoxShadow(
      color: GuFengColors.shadowSoft,
      blurRadius: 12,
      offset: Offset(0, 3),
    ),
  ];
  static const List<BoxShadow> medium = [
    BoxShadow(
      color: GuFengColors.shadow,
      blurRadius: 20,
      offset: Offset(0, 6),
    ),
  ];
}

class GuFengTheme {
  // System CJK fonts first — avoids Google Fonts dependency.
  // HTML renderer passes this string directly to CSS font-family,
  // so the browser falls back through the stack natively.
  static const _fontFamily = '"Songti SC", "STSong", "SimSun", "Noto Serif CJK SC", serif';

  static ThemeData light() {
    return ThemeData(
      brightness: Brightness.light,
      scaffoldBackgroundColor: GuFengColors.paper,
      fontFamily: _fontFamily,
      colorScheme: const ColorScheme.light(
        primary: GuFengColors.cinnabar,
        secondary: GuFengColors.indigo,
        surface: GuFengColors.paper,
        onSurface: GuFengColors.ink,
        onPrimary: GuFengColors.paper,
      ),
      textTheme: _buildTextTheme(GuFengColors.ink, GuFengColors.inkLight),
      appBarTheme: const AppBarTheme(
        backgroundColor: Colors.transparent,
        elevation: 0,
        centerTitle: true,
        foregroundColor: GuFengColors.ink,
        titleTextStyle: TextStyle(
          color: GuFengColors.ink,
          fontSize: 19,
          fontWeight: FontWeight.w600,
          fontFamily: _fontFamily,
          letterSpacing: 4,
        ),
      ),
      dividerColor: GuFengColors.ink.withValues(alpha: 0.15),
    );
  }

  static ThemeData dark() {
    return ThemeData(
      brightness: Brightness.dark,
      scaffoldBackgroundColor: GuFengColors.paperNight,
      fontFamily: _fontFamily,
      colorScheme: const ColorScheme.dark(
        primary: GuFengColors.cinnabarLight,
        secondary: GuFengColors.gold,
        surface: GuFengColors.paperNight,
        onSurface: GuFengColors.inkNight,
        onPrimary: GuFengColors.paperNight,
      ),
      textTheme: _buildTextTheme(GuFengColors.inkNight, GuFengColors.inkNightLight),
      appBarTheme: const AppBarTheme(
        backgroundColor: Colors.transparent,
        elevation: 0,
        centerTitle: true,
        foregroundColor: GuFengColors.inkNight,
        titleTextStyle: TextStyle(
          color: GuFengColors.inkNight,
          fontSize: 19,
          fontWeight: FontWeight.w600,
          fontFamily: _fontFamily,
          letterSpacing: 4,
        ),
      ),
      dividerColor: GuFengColors.inkNight.withValues(alpha: 0.15),
    );
  }

  static TextTheme _buildTextTheme(Color primary, Color secondary) {
    return TextTheme(
      displayLarge: TextStyle(
        color: primary,
        fontSize: 30,
        fontWeight: FontWeight.w500,
        height: 1.7,
        letterSpacing: 3,
        fontFamily: _fontFamily,
      ),
      displayMedium: TextStyle(
        color: primary,
        fontSize: 22,
        fontWeight: FontWeight.w400,
        height: 1.9,
        letterSpacing: 2,
        fontFamily: _fontFamily,
      ),
      titleLarge: TextStyle(
        color: primary,
        fontSize: 19,
        fontWeight: FontWeight.w500,
        letterSpacing: 1.5,
        fontFamily: _fontFamily,
      ),
      titleMedium: TextStyle(
        color: primary,
        fontSize: 16,
        fontWeight: FontWeight.w400,
        letterSpacing: 1,
        fontFamily: _fontFamily,
      ),
      bodyLarge: TextStyle(
        color: primary,
        fontSize: 16,
        height: 2.0,
        letterSpacing: 1,
        fontFamily: _fontFamily,
      ),
      bodyMedium: TextStyle(
        color: secondary,
        fontSize: 14,
        height: 1.9,
        letterSpacing: 0.5,
        fontFamily: _fontFamily,
      ),
      bodySmall: TextStyle(
        color: secondary,
        fontSize: 12,
        height: 1.7,
        letterSpacing: 0.3,
        fontFamily: _fontFamily,
      ),
      labelLarge: TextStyle(
        color: primary,
        fontSize: 14,
        fontWeight: FontWeight.w400,
        letterSpacing: 2,
        fontFamily: _fontFamily,
      ),
    );
  }
}
