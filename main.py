import os
#obtener la ruta de la carpeta donde se encuentra el archivo
folder_path = input("Ingresa la ruta donde se cuentra la carpeta: ")

files = os.listdir(folder_path)

new_name = input("Escribe el nombre que tendrá los archivos: ")

for i, file in enumerate(files):
    #Sacar la extencion del archivo para evitar dañarlo
    extension = os.path.splitext(file)[1]
    #Se usa para que file_path sea carpeta/archivo.exmaple
    oldfile_path = os.path.join(folder_path, file)

    #Verificar que no sea una carpeta
    if os.path.isfile(oldfile_path):
        new_filename = f"{new_name}_{i+1}{extension}"

        newfile_path = os.path.join(folder_path, new_filename)
        os.rename(oldfile_path, newfile_path)

