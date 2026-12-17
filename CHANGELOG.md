# Changelog

Формат за Keep a Changelog 1.1.0, версії за SemVer 2.0.0.

## [Unreleased]

## [0.1.0] - 2026-12-17

### Added
- Перший контейнерний реліз сервісу Бюро знахідок із Dockerfile та зафіксованими залежностями в `requirements.txt`.
- REST API для роботи з записами та перевірки стану (`GET /health`).
- Автоматична збірка й публікація образу в GHCR та створення GitHub Release за тегами `v*`.