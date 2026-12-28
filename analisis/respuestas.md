# Preguntas del laboratorio

## Predicciones antes de ejecutar
- Los ejercicios con diccionarios mostrarán que una cuenta válida modifica únicamente su propio saldo y que un monto no positivo no cambia ningún saldo.
- En la cuenta con saldo inicial de 500, depositar 100 debería devolver `True` y dejar el saldo en 600; retirar 200 debería devolver `True` y dejarlo en 400; retirar 600 debería devolver `False` y mantenerlo en 400.
- Si una persona se crea con edad negativa, la edad debe quedar normalizada o rechazarse mediante una validación explícita. He decidido rechazar el dato y establecer la edad en 0.
- En la lista de personas, deben identificarse los mayores de edad, filtrarse por carrera y calcularse el promedio solo si la lista no está vacía.

## ¿Cuál es la diferencia entre una clase y un objeto?
Una clase es el modelo o plano que define los atributos y métodos de un tipo de dato. Un objeto, también llamado instancia, es una creación concreta de esa clase con sus propios valores. Por ejemplo, `CuentaBancaria` es la clase y una cuenta con titular «Ana» y saldo 500 es un objeto.

## ¿Qué significa `self`?
`self` hace referencia al objeto actual dentro de una clase. Permite acceder y modificar los atributos y métodos propios de esa instancia; por ejemplo, `self.saldo` distingue el saldo de una cuenta del saldo de otra.

## Un error que detecté y cómo lo corregí
Todavía no pude detectar un error específico porque los archivos de los ejercicios están vacíos y no se han ejecutado. Al implementar el código, comprobaré los resultados con casos positivos y negativos y registraré aquí cualquier error real que encuentre y su corrección.

## Dudas para el jueves
¿Qué convención conviene usar cuando una validación rechaza un dato: mantener el valor original, usar una excepción o asignar un valor predeterminado?
