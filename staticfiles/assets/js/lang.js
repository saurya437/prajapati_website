const content={
hi:{
title:"एक संगठित प्रजापति समाज, एक सशक्त भविष्य",
sub:"कर्म, कला और कल्याण के माध्यम से समाज निर्माण"
},
en:{
title:"A United Prajapati Samaj, An Empowered Future",
sub:"Building society through work, art and welfare"
}
};
let lang="hi";
document.getElementById("langToggle").onclick=()=>{
  lang=lang==="hi"?"en":"hi";
  document.getElementById("hero-title").innerText=content[lang].title;
  document.getElementById("hero-subtitle").innerText=content[lang].sub;
  document.getElementById("langToggle").innerText=lang==="hi"?"EN":"हिंदी";
};