function translateText(){

let text = document.getElementById("inputText").value
let lang = document.getElementById("language").value

fetch("/translate",{

method:"POST",
headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
text:text,
lang:lang
})

})

.then(response=>response.json())
.then(data=>{
document.getElementById("outputText").innerText =
data.translated_text
})

}