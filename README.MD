# 🎮 Pin Ball en Pygame

Este proyecto es un juego sencillo estilo **Pin Ball** desarrollado con **Python y Pygame**.  
El objetivo es mantener la pelota rebotando con el rectángulo (bate) y acumular puntos cada vez que la pelota golpea el bate.  
Si la pelota toca el fondo de la ventana, el jugador pierde.

---

## 🚀 Funcionalidades principales

### 1. Menú inicial
- Al iniciar el programa aparece un menú con dos opciones:
  - **Iniciar (I):** Comienza el juego.
  - **Salir (S):** Cierra la aplicación.

### 2. Pelota
- La pelota se carga desde una imagen (`assets/ball.png`).
- Rebota contra las paredes laterales y el techo.
- Si toca el fondo de la ventana, se muestra la pantalla de **Game Over**.

### 3. Bate (rectángulo rojo)
- Se controla con las teclas **←** y **→**.
- Está limitado para no salirse de los bordes de la ventana.
- Cada vez que la pelota golpea el bate:
  - La dirección vertical de la pelota se invierte.
  - Se suma un punto al marcador.
  - Se genera un efecto visual de **confeti** 🎉.

### 4. Confeti
- Al golpear la pelota contra el bate, aparecen partículas de colores que simulan confeti.
- Las partículas tienen movimiento aleatorio y caen con gravedad.
- Se eliminan automáticamente al salir de la pantalla.

### 5. Marcador de puntos
- En la parte superior izquierda se muestra el número de veces que la pelota ha golpeado el bate.
- Al perder, se muestra el puntaje final en la pantalla de **Game Over**.

### 6. Pantalla de Game Over
- Aparece cuando la pelota toca el fondo.
- Muestra:
  - Texto **GAME OVER**.
  - El puntaje final.
  - Opciones:
    - **Reiniciar (R):** Comienza una nueva partida.
    - **Salir (S):** Cierra el juego.

---

## 🕹️ Controles

- **I:** Iniciar juego desde el menú.
- **S:** Salir del juego (en menú o Game Over).
- **← / →:** Mover el bate a la izquierda o derecha.
- **R:** Reiniciar después de perder.

---

## 📂 Estructura del proyecto
PinBall/ 
├── assets/ 
│ └── ball.png # Imagen de la pelota 
├── main.py # Código principal del juego 
  └── README.md # Documentación del proyecto

---

## ⚙️ Requisitos

- Python 3.x
- Pygame (`pip install pygame`)

---

## 📸 Vista general

1. Menú inicial con opciones de iniciar o salir.
2. Juego con pelota rebotando, bate controlado por el jugador y confeti al golpear.
3. Pantalla de Game Over con puntaje final y opción de reinicio.

---