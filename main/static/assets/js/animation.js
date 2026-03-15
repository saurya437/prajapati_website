gsap.from(".hero-content h1",{
y:40,
opacity:0,
duration:1
})

gsap.from(".hero-content p",{
y:40,
opacity:0,
delay:.3,
duration:1
})

gsap.from(".feature-card",{
y:40,
opacity:0,
stagger:.2,
duration:1
})
const menuToggle = document.getElementById("menuToggle");
const navLinks = document.getElementById("navLinks");

menuToggle.onclick = () => {

navLinks.classList.toggle("active");

};


/* navbar animation */

gsap.from(".navbar",{

y:-60,
opacity:0,
duration:1

});


/* footer animation */

gsap.from(".footer",{

y:50,
opacity:0,
duration:1,
scrollTrigger:".footer"

});