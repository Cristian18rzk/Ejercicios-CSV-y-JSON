import csv

def lista_aprendices():
 aprendices = []
 print(" !Bienvenido al programa!, porfavor seleccione alguna de las siguientes opciones: ")
 while True:
        menu = input(f"1-Agregar. \n2-Actualizar. \n3-leer. \n4-Salir.\n")
        match menu:
            case "1":
                with open('aprendices.csv', 'w', newline="", encoding="utf-8") as csvfile:
                    writer = csv.writer(csvfile)
                    writer.writerow(["Nombre", "Apellido", "Direccion", "Telefono", "Ficha"])
                    while True:
                        nombre = input("Nombre: ").capitalize()
                        apellido = input("Apellido: ").capitalize()
                        direccion = input("Direccion: ").capitalize()
                        telefono = input("Telefono: ")
                        ficha = input("Ficha: ")
                        aprendices.append(nombre)
                        aprendices.append(apellido)
                        aprendices.append(direccion)
                        aprendices.append(telefono)
                        aprendices.append(ficha)
                        writer.writerow([nombre, apellido, direccion, telefono, ficha])
                        salir = input("Desea agregar mas aprendices o salir :\n 1-Continuar \n 2-Salir ")
                        if salir == "2":
                            break
            case "2":

                with open("aprendices.csv", "r", encoding="utf-8") as csvfile:
                    reader = list(csv.DictReader(csvfile))

                if not reader:
                    print("No hay nigun registros para actualizar.")
                    continue

                campo = input(
                    "Ingrese el dato del campo a actualizar (Nombre, Apellido, Direccion, Telefono, Ficha): ").capitalize()
                buscar = input(f"Ingrese el dato actual del campo '{campo}': ").capitalize()
                nuevo_valor = input(f"Ingrese el nuevo dato para '{campo}': ").capitalize()

                actualizado = False
                for fila in reader:
                    if fila[campo] == buscar:
                        fila[campo] = nuevo_valor
                        actualizado = True

                if actualizado:
                    with open("aprendices.csv", "w", newline="", encoding="utf-8") as csvfile:
                        writer = csv.DictWriter(csvfile,
                                                fieldnames=["Nombre", "Apellido", "Direccion", "Telefono", "Ficha"])
                        writer.writeheader()
                        writer.writerows(reader)
                    print("Registro actualizado correctamente.")
                else:
                    print("No se encontró ningún dato.")

            case "3":
                with open("aprendices.csv", "r", encoding="utf-8") as csvfile:
                    reader = csv.DictReader(csvfile)
                    for linea in csvfile:
                        print(linea.strip())
            case "4":
                break
            case _:
                print("No se puede ingresar en el archivo ")

def main():
    lista_aprendices()
if __name__ == '__main__':
    main()









