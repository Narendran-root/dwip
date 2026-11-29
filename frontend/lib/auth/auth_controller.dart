import 'dart:convert';

import 'package:dio/dio.dart';
import 'package:flutter_riverpod/flutter_riverpod.dart';

import '../core/api_config.dart';

class AuthState {
  const AuthState(
      {this.token, this.email, this.role, this.isLoading = false, this.error});

  final String? token;
  final String? email;
  final String? role;
  final bool isLoading;
  final String? error;

  bool get isAuthenticated => token != null;

  AuthState copyWith({
    String? token,
    String? email,
    String? role,
    bool? isLoading,
    String? error,
    bool clearError = false,
    bool clearToken = false,
  }) {
    return AuthState(
      token: clearToken ? null : token ?? this.token,
      email: clearToken ? null : email ?? this.email,
      role: clearToken ? null : role ?? this.role,
      isLoading: isLoading ?? this.isLoading,
      error: clearError ? null : error ?? this.error,
    );
  }
}

class AuthController extends StateNotifier<AuthState> {
  AuthController() : super(const AuthState());

  final Dio _dio = Dio(BaseOptions(baseUrl: ApiConfig.baseUrl));

  Future<void> login({required String email, required String password}) async {
    state = state.copyWith(isLoading: true, clearError: true);
    try {
      final response = await _dio.post<Map<String, dynamic>>(
        '/auth/login',
        data: {'email': email, 'password': password},
      );
      final token = response.data?['access_token'] as String?;
      state = AuthState(
        token: token,
        email: email,
        role: _roleFromToken(token),
      );
    } on DioException catch (error) {
      state = state.copyWith(
        isLoading: false,
        error: error.response?.data.toString() ?? error.message,
      );
    }
  }

  Future<void> register({
    required String email,
    required String fullName,
    required String password,
  }) async {
    state = state.copyWith(isLoading: true, clearError: true);
    try {
      await _dio.post<Map<String, dynamic>>(
        '/auth/register',
        data: {
          'email': email,
          'full_name': fullName,
          'password': password,
          'role': 'analyst',
        },
      );
      await login(email: email, password: password);
    } on DioException catch (error) {
      state = state.copyWith(
        isLoading: false,
        error: error.response?.data.toString() ?? error.message,
      );
    }
  }

  void logout() {
    state = const AuthState();
  }

  String? _roleFromToken(String? token) {
    if (token == null) {
      return null;
    }
    try {
      final payload = token.split('.')[1];
      final normalized = base64Url.normalize(payload);
      final decoded = jsonDecode(utf8.decode(base64Url.decode(normalized)))
          as Map<String, dynamic>;
      return decoded['role'] as String?;
    } catch (_) {
      return null;
    }
  }
}

final authControllerProvider = StateNotifierProvider<AuthController, AuthState>(
  (ref) => AuthController(),
);
