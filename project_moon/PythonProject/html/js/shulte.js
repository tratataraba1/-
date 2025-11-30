var start_space = document.getElementById('start')
var get_number = document.getElementById('get_number')
var button = document.getElementsByClassName('button')
var arr = new Array(get_number.length)

var time_string = document.getElementById('time_string')

var hard = document.getElementById('hard')
var speed_song = document.getElementById('speed')
var slow_song = document.getElementById('slow')

function time(){
    var time_string_get = time_string.textContent.split(' ')[1]
    var hour = parseInt(time_string_get.split(':')[0],10)
    var min = parseInt(time_string_get.split(':')[1],10)
    var second = parseInt(time_string_get.split(':')[2],10)
    console.log(second)
    console.log(min)
    console.log(hour)
    if (second + 1 == 60){
        min+=1
        second=0
    }else{
        second+=1
    }
    if(min == 60){
        hour+=1
        min=0
    }
    time_string.textContent = 'Время: ' + (((hour<10) ? ('0'+hour) : (hour)) + ':'
                               + ((min<10) ? ('0'+min) : (min)) + ':'
                               + ((second<10) ? ('0'+second) : (second)))
}
var time_id = '';
function random_number(){
    for (let i = 1; i<=button.length;i++){
        arr[i-1] = i
    }
    arr.sort(() => 0.5 - Math.random())
    for (let i = 0; i<button.length;i++){
        button[i].textContent = arr[i]
    }
}
function start_shulte(){
    if (get_number.textContent == '0'){
        get_number.textContent = 1
        random_number()
        start_space.remove()
        time_id = setInterval(time,1000)
        if (hard.value == 'speed_song'){
            speed_song.play()
        }else if (hard.value == 'slow_song'){
            slow_song.play()
        }
        delete hard

    }
}
function click_button(number){
    if (get_number.textContent == button.length){
        get_number.textContent = "Ты молодец"
        clearInterval(time_id)
        data = {'time':time_string.textContent.split(' ')[1]}
        POST_server(data)
    }
    if (button[number].textContent == get_number.textContent){
        random_number()
        get_number.textContent = parseInt(get_number.textContent, 10) + 1
    }
}
function POST_server(data){
    fetch('/shulte_time',{method:'POST',headers:{'Content-Type':'application/json'},body: JSON.stringify(data)})
}