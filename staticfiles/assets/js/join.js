const photoInput=document.getElementById("photoInput")

const preview=document.getElementById("preview")

photoInput.addEventListener("change",function(){

const file=this.files[0]

if(file){

preview.style.display="block"

preview.src=URL.createObjectURL(file)

}

})


function closePopup(){

document.getElementById("successPopup").style.display="none"

}