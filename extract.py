import requests
from bs4 import BeautifulSoup
import argparse
import re
import os
from urllib.parse import urlparse
import urllib.parse



def get_args():
    parser = argparse.ArgumentParser(description="Cette commande liste et télécharge soit les images et/ou vidéos d'une page web à partir d'une URL fournie en argument." ,
                                      epilog="Auteurs: Mariam Traore ")
    parser.add_argument("url", type=str, help="url de la page HTML5")
    parser.add_argument("-i", "--ignore-images", help="retourne pas les img", action="store_true")
    parser.add_argument("-v", "--ignore-videos", help="retourne pas les videos", action="store_true")
    parser.add_argument("-r", "--regex", help=" filtrer les noms des ressources", default=None)
    parser.add_argument("-p", "--path", help="Dossier où telecharger les ressources", default=None)
 
   
    return parser.parse_args()

def is_image(url):
    ext_img = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}
    return any(url.lower().endswith(ext) for ext in ext_img)

def is_video(url):
    ext_vid = ('.mp4', '.avi', '.mov', '.wmv', '.flv', '.mkv', '.webm')
    return any(url.lower().endswith(ext) for ext in ext_vid)

#fonction qui retourne toutes les videos et images et store la liste de leur url dans des listes
def get_all(html, base_url,regex=None, ignore_images=False, ignore_videos=False):
    vidimg = []
    urlvidimg=[]

    content = html.find_all(["video", "img", "meta"], recursive=True)

    for tag in content:
        if tag.name == "img" and tag.get("src") and not ignore_images:
            src = tag["src"]
            src= urllib.parse.urljoin(base_url, src)
            if not regex or re.search(regex, src):
                if tag.get("alt"):
                    alt = tag["alt"]
                    vidimg.append(("IMAGE",src , alt))
                    urlvidimg.append(src)
                else:
                    vidimg.append(("IMAGE",src))
                    urlvidimg.append(src)

        elif tag.name == "video" and not ignore_videos:
            if not regex or re.search(regex, src):
                if tag.get("src"):
                    src=tag["src"]
                    src= urllib.parse.urljoin(base_url, src)
                    vidimg.append(("VIDEO", src))
                    urlvidimg.append(src)
            
                else: 
                    for source in tag.find_all("source"):
                       if source.get("src"):
                            src=source["src"]
                            src= urllib.parse.urljoin(base_url, src)
                            vidimg.append(("VIDEO", src))
                            urlvidimg.append(src)

        elif tag.name == "meta" and tag.get("content"):
            proper = tag.get("property", "").lower()
            src = tag["content"]
            src= urllib.parse.urljoin(base_url, src)
            
            if proper in ["image", "og:image", "twitter:image"] and not ignore_images:
                if not regex or re.search(regex, src):
                    vidimg.append(("IMAGE", src))
                    urlvidimg.append(src)
                    
            elif proper in ["video", "og:video", "twitter:video"] and not ignore_videos:
                if not regex or re.search(regex, src):
                    vidimg.append(("VIDEO", src))
                    urlvidimg.append(src)

    return vidimg,urlvidimg
#fonction qui télécharge soit les images et ou les videos a partir d'une liste d'url 
def downloadp(base_url,urls,mypath):
    if isinstance(urls, str):
        urls = [urls]
    
    os.makedirs(mypath, exist_ok=True)

    for url in urls:
        url= urllib.parse.urljoin(base_url, url)
        filename=os.path.basename(urlparse(url).path)
        filepath = os.path.join(mypath,filename)

        try:
            response = requests.get(url, stream=True)
            if response.status_code == 200:
                with open(filepath, "wb") as f:
                    for chunk in response.iter_content(1024):
                        f.write(chunk)
                #if is_image(url) :
                  #  print(f"IMAGE {filename}")
               # elif is_video(url):
                   # print(f"VIDEO {filename}")
            else:
                print(f"Erreur : Impossible de télécharger {url}")
        except Exception as e:
            print(f" Erreur du téléchargement de {url}: {e}")

def main():
    args = get_args()
    myurl=args.url
    try:
        response = requests.get(myurl)
        response.raise_for_status()  
    except requests.RequestException as e:
        print("Erreur :",e)
        exit(1)

    html=BeautifulSoup(response.text, "html.parser")

    imgvid,imgvid_url = get_all(html,myurl,args.regex,args.ignore_images,args.ignore_videos)

    if args.path:
         print("PATH",args.path)
         downloadp(myurl,imgvid_url,args.path)
         for iv in imgvid:
            if len(iv) == 3:  # IMAGE avec alt
                 print(f'{iv[0]} {iv[1]} "{iv[2]}"')  
            else:  
                print(f"{iv[0]} {iv[1]}")
    

    else:
        print ("PATH",myurl)
        for iv in imgvid:
            if len(iv) == 3:  # IMAGE avec alt
                 print(f'{iv[0]} {iv[1]} "{iv[2]}"')  
            else:  
                print(f"{iv[0]} {iv[1]}")
if __name__ == "__main__":
 main()