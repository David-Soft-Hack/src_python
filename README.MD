# 🎮 Juego del Ahorcado con Pygame

Este proyecto implementa el clásico juego del **Ahorcado** utilizando la librería **pygame**.  
El jugador debe adivinar una palabra secreta ingresando letras desde el teclado.  
Cada error dibuja una parte del muñeco hasta completar los 6 intentos disponibles.

---

## ⚙️ Funcionalidades principales

### 1. Pantalla de inicio
- Muestra un mensaje de bienvenida.
- El jugador debe presionar **ESPACIO** para comenzar la partida.
- Permite iniciar múltiples partidas sin cerrar la aplicación.

### 2. Selección de palabra
- Se elige aleatoriamente una palabra de una lista predefinida.
- La palabra se mantiene oculta y se muestra con guiones bajos `_`.

### 3. Dibujo del ahorcado
- Se dibuja progresivamente el muñeco según los intentos fallidos:
  - Cabeza
  - Cuerpo
  - Brazos
  - Piernas
- Máximo de **6 intentos** antes de perder.

### 4. Entrada de letras
- El jugador ingresa letras desde el teclado.
- Se valida que la entrada sea una sola letra alfabética.
- Las letras correctas se revelan en la palabra.
- Las letras incorrectas aumentan el contador de intentos.

### 5. Verificación de estado
- **Victoria**: cuando todas las letras de la palabra han sido adivinadas.
- **Derrota**: cuando el jugador alcanza los 6 intentos fallidos.
- Se muestran mensajes en pantalla indicando el resultado.

### 6. Reinicio del juego
- Tras ganar o perder, se muestra un mensaje:
  - "Presiona R para reiniciar".
- El jugador puede reiniciar la partida sin cerrar la aplicación.
- El flujo vuelve a la pantalla de inicio.

---

## 🔄 Flujo del juego

1. **Pantalla de inicio** → Espera que el jugador presione **ESPACIO**.  
2. **Juego en curso** → El jugador ingresa letras y se dibuja el ahorcado.  
3. **Final de partida** → Se muestra mensaje de victoria o derrota.  
4. **Reinicio** → El jugador presiona **R** para volver a empezar.  

---

## 🚀 Mejoras posibles
- Agregar un **teclado virtual en pantalla** con botones de letras.  
- Usar **imágenes** en lugar de líneas para el muñeco.  
- Implementar un contador de partidas ganadas/perdidas.  
- Añadir niveles de dificultad con más o menos intentos.  

---

## 📦 Requisitos
- Python 3.x  
- Librería `pygame` instalada:
```bash
pip install pygame
