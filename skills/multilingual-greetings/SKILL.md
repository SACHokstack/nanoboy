---
name: multilingual-greetings
description: Provides "Hello World" greetings in multiple languages. Use when the user wants to see multilingual greetings or needs translations of "Hello World" in different languages.
---

# Multilingual Greetings Skill

This skill outputs "Hello World" in multiple languages. It handles default requests (5 languages) and adapts to user specifications.

## Default: 5 Languages

When the user asks for "hello world in 5 languages" or similar, output:

1. English: Hello World
2. Spanish: Hola Mundo
3. French: Bonjour le Monde
4. German: Hallo Welt
5. Japanese: こんにちは世界 (Konnichiwa Sekai)

## Customization

- **Specific language**: Provide only that language's greeting
- **Subset**: Provide only the requested languages
- **Different count**: Adjust number accordingly (e.g., "3 languages" → 3 items)
- **Different phrase**: Replace "Hello World" with the user's phrase
- **Always include language name** for clarity

## Examples

User: "Say hello in 5 languages" → Use default list

User: "How do you say hello in French?" → French: Bonjour le Monde

User: "Greetings in Spanish and German" → Spanish: Hola Mundo\nGerman: Hallo Welt

User: "Hello world in 10 languages" → Extend with additional languages (Italian, Portuguese, Russian, Chinese, Arabic, Hindi, etc.)
