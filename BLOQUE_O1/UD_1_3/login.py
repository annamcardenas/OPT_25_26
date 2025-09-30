print("=== SISTEMA DE LOGIN ===")

usuario_correcto = "admin"
contrasena_correcta = "1234"

usuario_ingresado = input("Ingresa tu usuario: ")
contrasena_ingresada = input("Ingresa tu contraseña: ")

if (usuario_ingresado == usuario_correcto) and (contrasena_ingresada == contrasena_correcta):
    print("✅ Acceso concedido")
else:
    print("❌ Acceso denegado")