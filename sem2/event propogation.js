const div2=document.querySelector('.container')
const div=document.querySelector('.outer')
const button=document.querySelector('.btn')

div2.addEventListener('click',()=>(console.log(div2)))
div.addEventListener('click',()=>(console.log(div)))
button.addEventListener('click',()=>(console.log(buton)))

// //div2.addEventListener('click',()=>(console.log(div2)),true)
// div.addEventListener('click',()=>(console.log(div)),true)
// button.addEventListener('click',()=>(console.log(buton)),true)
//agar ham true krte h to capturing event k hisab s order decide hoga
//nhi to normal sequence off cature - target - bubble ka hoga

console.log(hello)

