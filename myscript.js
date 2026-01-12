let tableViewContent = "";
let imageSources = []; 
let videoSources = [];
let medias = [];

document.addEventListener("DOMContentLoaded", function () {

    // RECUPERATION DES IMAGES ET VIDEOS 

    const images = document.getElementsByTagName("img");
    for (let i = 0; i < images.length; i++) {
      const src = images[i].getAttribute("src");
      const alt = images[i].getAttribute("alt");
      imageSources.push({ src, alt });
    }
    const videos = document.getElementsByTagName("video");
    for (let i = 0; i < videos.length; i++) {
      let src = videos[i].getAttribute("src");
      if (!src) {
        const sourceElem = videos[i].querySelector("source");
        src = sourceElem ? sourceElem.getAttribute("src") : "";
      }
      const caption = videos[i].getAttribute("data-caption") || videos[i].getAttribute("title") || "sans caption";
      if (src) {
        videoSources.push({ src, caption });
      }
    }
    for (let i = 0; i < imageSources.length; i++) {
      medias.push({
        type: 'image',
        src: imageSources[i].src,
        alt: imageSources[i].alt ? imageSources[i].alt : "sans description"
      });
    }
    for (let i = 0; i < videoSources.length; i++) {
      medias.push({
        type: 'video',
        src: videoSources[i].src,
        caption: videoSources[i].caption ? videoSources[i].caption : "sans caption"
      });
    }
    
    const btnCarrousel = document.getElementById("carrousel");
    const btnGalerie = document.getElementById("galerie");
    const tableView = document.getElementById("tableView");
    const dynamicContent = document.getElementById("dynamicContent");

    // CHANGEMENT DE VUE 

    if (tableView) {
        tableViewContent = tableView.innerHTML; 
    }
    
    if (btnCarrousel) {
        btnCarrousel.addEventListener("click", () => showView("carrousel"));
    }
    if (btnGalerie) {
        btnGalerie.addEventListener("click", () => showView("galerie"));
    }
    
    window.tableView = tableView;
    window.dynamicContent = dynamicContent;
});

function showView(viewType) {
    tableView.style.display = "none";
    dynamicContent.innerHTML = "";
    
    if (viewType === "carrousel") {
        createCarousel();
    } else if (viewType === "galerie") {
        createGalerie();
    }
}

//ON CREE PAR SCRIPATAGE LA VUE CAROUSEL PROGRESSIVEMENT AVEC LA LIBRAIRIE BOOTSTRAP ET LES IMG/VIDEOS 
function createCarousel() {
    if (medias.length === 0) {
      alert("Aucun média !");
      return;
    }
    
    let indicat = `<div class="carousel-indicators">`;
    for (let i = 0; i < medias.length; i++) {
        indicat += `<button type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide-to="${i}" ${i === 0 ? 'class="active" aria-current="true"' : ''} aria-label="Slide ${i+1}"></button>`;
    }
    indicat += `</div>`;
    
    let carouselHTML = `
       <h1 class="text-center m-4">Visualisateur</h1>
       <div id="carouselExampleIndicators" class="carousel slide" data-bs-ride="carousel">
         ${indicat}
         <div class="carousel-inner">
    `;
    
    for (let i = 0; i < medias.length; i++) {
        let activeClass = (i === 0) ? "active" : "";
        if (medias[i].type === 'image') {
          let altText = medias[i].alt ? medias[i].alt : " ";
          carouselHTML += `
             <div class="carousel-item ${activeClass}">
               <img src="${medias[i].src}" class="d-block w-100" alt="${altText}">
               <div class="carousel-caption d-none d-md-block">
                  <p>${altText}</p>
               </div>
             </div>
          `;
        } else if (medias[i].type === 'video') {
          let captionText = medias[i].caption ? medias[i].caption : " ";
          carouselHTML += `
             <div class="carousel-item ${activeClass}">
               <video class="d-block w-100" controls>
                 <source src="${medias[i].src}" type="video/mp4">
                 Votre navigateur ne supporte pas la balise vidéo.
               </video>
               <div class="carousel-caption d-none d-md-block">
                  <p>${captionText}</p>
               </div>
             </div>
          `;
        }
    }
    
    carouselHTML += `
         </div>
         <button class="carousel-control-prev" type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide="prev">
           <span class="carousel-control-prev-icon" aria-hidden="true"></span>
           <span class="visually-hidden">Previous</span>
         </button>
         <button class="carousel-control-next" type="button" data-bs-target="#carouselExampleIndicators" data-bs-slide="next">
           <span class="carousel-control-next-icon" aria-hidden="true"></span>
           <span class="visually-hidden">Next</span>
         </button>
       </div>
       <button class="btn btn-primary" id="backBtn">Retour</button>
    `;
    
    dynamicContent.innerHTML = carouselHTML;
    
    document.getElementById("backBtn").addEventListener("click", function () {
        dynamicContent.innerHTML = "";
        tableView.style.display = "block";
    });
}

//ON CREE PAR SCRIPATAGE LA VUE GALERIE PROGRESSIVEMENT AVEC LA LIBRAIRIE BOOTSTRAP ET LES IMG/VIDEOS 
function createGalerie(){
    if (medias.length === 0) {
        alert("Aucun média !");
        return;
    }
    
    let galerieHTML = `
      <h1 class="text-center m-4">Visualisateur</h1>
      <div class="row">
    `;
    
    for (let i = 0; i < medias.length; i++) {
        if (medias[i].type === 'image') {
          galerieHTML += `
            <div class="col-sm-6 col-md-4 mb-4 p-2">
              <img src="${medias[i].src}" class="img-fluid" alt="${medias[i].alt}">
            </div>
          `;
        } else if (medias[i].type === 'video') {
          galerieHTML += `
            <div class="col-sm-6 col-md-4 mb-4 p-2">
              <video class="img-fluid" controls>
                <source src="${medias[i].src}" type="video/mp4">
                Votre navigateur ne supporte pas la balise vidéo.
              </video>
              <p>${medias[i].caption}</p>
            </div>
          `;
        }
    }
    
    galerieHTML += `
      </div>
      <button class="btn btn-primary" id="backBtn">Retour</button>
    `;
    
    dynamicContent.innerHTML = galerieHTML;
    
    document.getElementById("backBtn").addEventListener("click", function () {
      dynamicContent.innerHTML = "";
      tableView.style.display = "block";
    });
}
