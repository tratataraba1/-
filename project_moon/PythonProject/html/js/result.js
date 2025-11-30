var leaderboard = document.getElementsByClassName("leaderboard")
console.log(leaderboard)
async function fetchData () {
    try {
      const response = await fetch('http://127.0.0.1:8000/time_10'); // Адрес вашего API
      const data = await response.json();
      console.log(data)
      return data["time_10"];
    } catch (error) {
      console.error('Ошибка при получении данных:', error);
    }
  }
  (async () => {
    leaderboard[0].innerHTML = "Последние результаты:<br>" + await fetchData()
})();