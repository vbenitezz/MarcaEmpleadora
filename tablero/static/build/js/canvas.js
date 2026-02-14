document.addEventListener('DOMContentLoaded', function() {
    var ctx = document.getElementsByClassName("canvasDoughnut")[0].getContext("2d");
    var computedStyle = window.getComputedStyle(document.body);
    var fontFamily = computedStyle.fontFamily;
    var fontSize = computedStyle.fontSize;
    var myDoughnutChart = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: ['Instagram', 'Facebook', 'Computrabajo'],
            datasets: [{
                data: [porcentajeInstagram, porcentajeFacebook, porcentajeComputrabajo],
                backgroundColor: ["#26B99A", "#9B59B6", "#3498DB"]
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: false,
            plugins: {
                legend: {
                    labels: {
                        font: {
                            size: 15, 
                            family: "'Helvetica Neue', 'Helvetica', 'Arial', sans-serif"
                        },
                        color: '#73879C'
                    }
                }
            }
           
        }
    });
});
//"#BDC3C7","#9B59B6","#E74C3C","#26B99A","#3498DB"
//[porcentajeInstagram, porcentajeFacebook, porcentajeComputrabajo]
//['Instagram', 'Facebook', 'Computrabajo']