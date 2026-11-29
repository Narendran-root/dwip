import 'package:flutter/material.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import 'auth_controller.dart';

class LoginScreen extends ConsumerStatefulWidget {
  const LoginScreen({super.key});

  @override
  ConsumerState<LoginScreen> createState() => _LoginScreenState();
}

class _LoginScreenState extends ConsumerState<LoginScreen> {
  final email = TextEditingController(text: 'analyst@example.com');
  final fullName = TextEditingController(text: 'Security Analyst');
  final password = TextEditingController(text: 'StrongPassword123');
  bool registerMode = false;

  @override
  void dispose() {
    email.dispose();
    fullName.dispose();
    password.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final auth = ref.watch(authControllerProvider);
    return Scaffold(
      appBar: AppBar(title: const Text('DWIP Login')),
      body: Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 420),
          child: Padding(
            padding: const EdgeInsets.all(24),
            child: Column(
              mainAxisSize: MainAxisSize.min,
              crossAxisAlignment: CrossAxisAlignment.stretch,
              children: [
                if (registerMode)
                  TextField(
                    controller: fullName,
                    decoration: const InputDecoration(labelText: 'Full name'),
                  ),
                TextField(
                  controller: email,
                  decoration: const InputDecoration(labelText: 'Email'),
                ),
                TextField(
                  controller: password,
                  obscureText: true,
                  decoration: const InputDecoration(labelText: 'Password'),
                ),
                const SizedBox(height: 16),
                FilledButton(
                  onPressed: auth.isLoading
                      ? null
                      : () {
                          if (registerMode) {
                            ref.read(authControllerProvider.notifier).register(
                                  email: email.text.trim(),
                                  fullName: fullName.text.trim(),
                                  password: password.text,
                                );
                          } else {
                            ref.read(authControllerProvider.notifier).login(
                                  email: email.text.trim(),
                                  password: password.text,
                                );
                          }
                        },
                  child: Text(registerMode ? 'Register and login' : 'Login'),
                ),
                TextButton(
                  onPressed: () => setState(() => registerMode = !registerMode),
                  child: Text(registerMode
                      ? 'Use existing account'
                      : 'Create analyst account'),
                ),
                if (auth.error != null)
                  Text(
                    auth.error!,
                    style:
                        TextStyle(color: Theme.of(context).colorScheme.error),
                  ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
