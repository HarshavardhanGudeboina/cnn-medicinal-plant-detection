const imageInput = document.getElementById("imageInput")
const previewImage = document.getElementById("previewImage")
const predictBtn = document.getElementById("predictBtn")
const prediction = document.getElementById("prediction")
const loader = document.getElementById("loader")

let file

imageInput.addEventListener("change", function(){

file = this.files[0]

previewImage.src = URL.createObjectURL(file)
previewImage.style.display = "block"

})

predictBtn.addEventListener("click", function(){

if(!file){
alert("Please upload an image first")
return
}

let formData = new FormData()
formData.append("file", file)

loader.style.display = "block"
prediction.innerHTML = ""

fetch("/predict",{

method:"POST",
body:formData

})

.then(res=>res.text())
.then(data=>{

loader.style.display = "none"
prediction.innerHTML = "Prediction: " + data

})

})