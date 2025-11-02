# The Quest 

**The Quest** es un juego de aventura espacial desarrollado en Python con Pygame. El jugador controla una nave espacial con el objetivo de sobrevivir durante el mayor tiempo posible, esquivando obstáculos y aterrizando en planetas seguros en un universo post-apocalíptico.

---

## Descripción

En el año 3058, la Tierra ya no es habitable. Como piloto de la nave 'Aura', tu misión es encontrar un nuevo hogar para la humanidad. Debes esquivar obstaculos espaciales y aterrizar con precisión en planetas seguros. ¡El destino de todos está en tus manos!

---

## Características

- **3 niveles progresivos** de dificultad
- **Control de nave** con teclas de flecha
- **Sistema de puntuación** y récords
- **Efectos de sonido** (explosiones)
- **Animaciones de colisión** y explosión
- **Obstáculos variados** (alienígenas, monstruos, meteoritos)
- **Sistema de vidas** y puntuación
- **Tabla de récords** con SQLite

---

## Requisitos

- Python 3.7+
- Pygame 2.6.1

---

## Instalación

1. **Clona o descarga el proyecto**
2. **Instala las dependencias:**
   ```bash
   pip install -r requirements.txt
   ```

---

## Cómo Jugar

1. **Iniciar el juego:**
   ```bash
   python main.py
   ```

2. **Controles:**
   - **Flecha ARRIBA/ABAJO**: Mover la nave
   - **ESPACIO**: Comenzar juego / Continuar
   - **ENTER**: Ir a récords
   - **ESC**: Salir / Volver al menú
   - **X**: Ver instrucciones

3. **Objetivo:**
   - Sobrevive esquivando obstáculos
   - Completar los 3 niveles
   - Lograr la puntuación más alta

---

## Mecánicas del Juego

- **Niveles**: 3 niveles con aumento de velocidad y frecuencia de obstáculos
- **Vidas**: 3 vidas, se pierde una por colisión
- **Puntuación**: +1 por frame sobrevivido, -50 por colisión
- **Aterrizaje automático**: Al final de cada nivel, la nave aterriza automáticamente
- **Sistema de récords**: Guarda las 5 mejores puntuaciones en SQLite

---

## Recursos

- **Imágenes**: Fondos espaciales, nave, obstáculos, explosión
- **Sonidos**: Efecto de explosión
- **Fuentes**: Tipografía del sistema

---

## Tecnologías Utilizadas

- **Python 3**
- **Pygame 2.6.1**
- **SQLite3** (para récords)
- **Módulos estándar**: os, random, sqlite3

---

## Base de Datos

La tabla `records` contiene:
- `id`: Identificador único
- `iniciales`: Iniciales del jugador (3 caracteres)
- `puntuacion`: Puntuación obtenida

---