var button = document.getElementsByClassName('button')
var arr_color = ['rgb(0,255,0)','rgb(0,255,226)','rgb(0,0,255)','rgb(255,0,0)','rgb(255,142,0)','rgb(195,0,255)','rgb(255,248,0)','rgb(0,0,0)']
var textPost = document.getElementById('textPost')
var field_color = document.getElementById('field_color');
function request_style(color,number){
    if (window.getComputedStyle( field_color ,null).getPropertyValue('background-color') == color){
        button[number].style.backgroundColor = 'green'
        setTimeout(()=>{button[number].style.backgroundColor = 'white'},1000)
    }else{
        button[number].style.backgroundColor = 'red'
        setTimeout(()=>{button[number].style.backgroundColor = 'white'},1000)
    }
    field_color.style.backgroundColor = arr_color[Math.floor(Math.random() * arr_color.length)]
}