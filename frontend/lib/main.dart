import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'auth/auth_controller.dart';
import 'auth/login_screen.dart';
import 'dashboard/dashboard_screen.dart';

void main() {
  runApp(const ProviderScope(child: DwipApp()));
}

class DwipApp extends StatelessWidget {
  const DwipApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'DWIP',
      theme: ThemeData(
        colorScheme: ColorScheme.fromSeed(seedColor: const Color(0xFF2563EB)),
        useMaterial3: true,
      ),
      home: const AuthGate(),
    );
  }
}

class AuthGate extends ConsumerWidget {
  const AuthGate({super.key});

  @override
  Widget build(BuildContext context, WidgetRef ref) {
    final auth = ref.watch(authControllerProvider);
    return auth.isAuthenticated ? const DashboardScreen() : const LoginScreen();
  }
}
