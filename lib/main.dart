import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'app/main_shell.dart';
import 'core/theme/theme.dart';
import 'features/settings/settings_page.dart';

void main() {
  WidgetsFlutterBinding.ensureInitialized();
  SystemChrome.setSystemUIOverlayStyle(
    const SystemUiOverlayStyle(
      statusBarColor: Colors.transparent,
      statusBarIconBrightness: Brightness.dark,
    ),
  );
  runApp(const ProviderScope(child: GuShiCiApp()));
}

class GuShiCiApp extends ConsumerWidget {
  const GuShiCiApp({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final mode = ref.watch(themeModeProvider);
    return MaterialApp(
      title: '诗语',
      debugShowCheckedModeBanner: false,
      themeMode: mode,
      theme: GuFengTheme.light(),
      darkTheme: GuFengTheme.dark(),
      home: const MainShell(),
    );
  }
}
