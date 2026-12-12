# window

Создаёт обычное desktop-окно через PyQt6. Dex установит PyQt6 автоматически командой `dx install window` (интернет нужен во время установки).

## API

- `window.create(title, width, height)` — создаёт окно.
- `window.label(text)` — добавляет текстовую метку.
- `window.button(text)` — добавляет кнопку; при нажатии выводится окно-сообщение.
- `window.show()` — показывает окно и запускает обработку событий.

## Пример Dex

```python
import window

window.create("Моя Windows-программа", 420, 300)
window.label("Привет из Dex!")
window.button("Нажми меня")
window.show()
```
