const galleryCards=document.querySelectorAll(".gallery-card img")

const lightbox=document.getElementById("lightbox")

const lightboxImg=document.querySelector(".lightbox-img")

const closeBtn=document.querySelector(".close")

galleryCards.forEach(img=>{

img.addEventListener("click",()=>{

lightbox.style.display="flex"

lightboxImg.src=img.src

})

})

closeBtn.onclick=()=>{

lightbox.style.display="none"

}