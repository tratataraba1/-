var color = document.getElementById('field_color')
var number = document.getElementById('number')
var wait = document.getElementById('wait')
var answer = document.getElementById('answer')
var arr = ['rgb(255,0,0)','rgb(0,255,0)']
var result = 0
var max_iteratoin = 5
var iteration = 0
var time_id = ''
function number_random(){
    color.style.backgroundColor = arr[Math.floor(Math.random() * arr.length)]
    number.textContent = Math.floor(Math.random() * 25 + 1)
    if (window.getComputedStyle(color,null).getPropertyValue('background-color') == 'rgb(255, 0, 0)'){
        result = result - parseInt(number.textContent,10)
    }else{
        result = result + parseInt(number.textContent,10)
    }
    if (iteration == max_iteratoin){
        clearInterval(time_id)
        wait.textContent = "Отвечайте"
    }
    iteration+=1
}
number_random()
time_id = setInterval(number_random,5000)
function examination(){
    if (iteration - 1 == max_iteratoin){
        if (parseInt(answer.value,10) == result){
            wait.textContent = "Верно"
        }else{
            wait.textContent = "Неверно"
        }
    }
}