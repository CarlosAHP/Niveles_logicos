from model.response_handler import ResponseHandler

def main():
    print("¡Bienvenido al Chatbot Médico!")
    print("Escribe 'salir' para terminar la sesión.\n")

    handler = ResponseHandler()

    while True:
        user_input = input("Tú: ")
        if user_input.lower() in ["salir", "exit"]:
            print("¡Hasta luego!")
            break

        # Mostrar menú de niveles lógicos
        print("\nSelecciona el nivel lógico para la respuesta:")
        print("1. Precisa")
        print("2. Equilibrada")
        print("3. Creativa")
        
        try:
            level_choice = int(input("Selecciona una opción (1, 2, 3): "))
            
            if level_choice == 1:
                response = handler.get_response(user_input, level='precise')
            elif level_choice == 2:
                response = handler.get_response(user_input, level='balanced')
            elif level_choice == 3:
                response = handler.get_response(user_input, level='creative')
            else:
                print("Opción inválida. Respondiendo con nivel equilibrado por defecto.")
                response = handler.get_response(user_input, level='balanced')
            
            print(f"\nBot Médico (Nivel {level_choice}): {response}\n")
        
        except ValueError:
            print("Por favor, ingresa un número válido (1, 2, 3).\n")

if __name__ == "__main__":
    main()
