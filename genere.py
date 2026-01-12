import sys
import argparse
import urllib.parse
"""
Nom et Prenoms : Traore Mariam Marina 
Matricule : 20291511
Programme :
Ce programme a pour but la creation d'une page html qui presente les images et ou videos d'un autre site web
Ce code a pratiquement ete ecrit avec la magique librairie de Bootstrap 
"""

def is_video(file_name):
    return file_name.lower().endswith((".mp4", ".avi", ".mov", ".wmv", ".flv", ".mkv", ".webm"))

 # Cette fonction permet a partir d'une liste d'image et/ou video extrait de retourner une page HTML 
def generehtml(imgvidlist, output_file):
    MyHtlm = """<!DOCTYPE html>
<html lang="fr">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Visualisateur</title>
   <link rel="stylesheet" href="mystyle.css">

    <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css">
</head>
<body>

 <div class="container" >
    <div id = "tableView">
   
     
        <h1 class="text-center mt-4">Visualisateur</h1>
        <p class="text-center mt-4">D'Images/Videos</p>
        <table class="table table-hover">
            <thead>
                <tr>
                    <th scope="col">Ressource</th>
                    <th scope="col">Alt</th>
                </tr>
            </thead>
            <tbody>
    """

    mymodal = ""  

    for i, (src, alt) in enumerate(imgvidlist):
      
        alt_text = alt if alt else "NA"

        
        MyHtlm += f"""
            <tr data-bs-toggle="modal" data-bs-target="#imageModal{i}">
                <td>{src}</td>
                <td>{alt_text}</td>
            </tr>
        """


    #ON GENERE DYNAMIQUEMENT LE MODAL 
        mymodal += f"""
    <div class="modal fade" id="imageModal{i}" tabindex="-1" aria-labelledby="imageModalLabel{i}" aria-hidden="true">
        <div class="modal-dialog">
            <div class="modal-content">
                <div class="modal-header">
                    <h5 class="modal-title" id="imageModalLabel{i}">{alt_text}</h5>
                </div>
                <div class="modal-body text-center">
                """
        if is_video(src):
            mymodal += f"""
            <video controls class="img-fluid">
                        <source src="{src}" type="video/mp4">
                        Votre navigateur ne supporte pas les vidéos.
                    </video>
                """
        else:
            mymodal += f"""
                    <img src="{src}" class="img-fluid" alt="{alt_text}">
        """

            # Fermeture du modal Bootstrap
        mymodal += """
                    </div>
                </div>
            </div>
        </div>
        """

    MyHtlm += """      
            </tbody>
        </table>

        <div class="text-center mt-4">
            <button class="btn btn-primary btn-lg mx-4" id="carrousel"> Carrousel </button>
            <button class="btn btn-primary btn-lg mx-4" id="galerie"> Galerie </button>
        </div>
    </div>
    </div>
    <div id="dynamicContent">

    </div>
"""
    MyHtlm += mymodal
    MyHtlm += """
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    <script src="myscript.js"></script>

</body>
</html>
    """

 # Écriture dans le fichier html de sortie 
    with open(output_file, "w") as f:
        f.write(MyHtlm)
    

def main ():
    # Arguments 
    parser = argparse.ArgumentParser(description="Génération de la page HTML des images et vidéos")
    parser.add_argument("output_file", type=str, help="Nom de la page de sortie")
    args = parser.parse_args()

    # on skip la premiere ligne qui retourne le path 
    first_line = sys.stdin.readline().strip()


    imgvidlist = []

    # Lire les autres lignes pour récupérer les Images et Videos 
    for l in sys.stdin:
        parts = l.strip().split(" ", 2)  
        if len(parts) >= 2:
            src = parts[1]
            alt = parts[2].strip('"') if len(parts) == 3 else ""
            imgvidlist.append((src, alt))

    # Générer le fichier HTML
    generehtml(imgvidlist, args.output_file)

main()
