import streamlit.components.v1 as components
import json


def show_simulation(signals):

    data = json.dumps({
        road: info["signal"]
        for road, info in signals.items()
    })

    html = """
    <html>
    <head>
    <style>
    body {
        margin: 0;
        background: #0f172a;
        color: white;
        font-family: Arial;
        text-align: center;
    }
    canvas {
        width: 100%;
        max-width: 850px;
        border-radius: 15px;
    }
    </style>
    </head>

    <body>

    <h2>Smart City Traffic Simulation</h2>
    <p>Adaptive Signals | Animated Vehicles</p>

    <canvas id="city" width="850" height="500"></canvas>

    <script>

    const signals = SIGNAL_DATA;
    const canvas = document.getElementById("city");
    const ctx = canvas.getContext("2d");

    const cars = [
        {road:"North", p:30, color:"#38bdf8"},
        {road:"North", p:110, color:"#facc15"},
        {road:"South", p:20, color:"#f97316"},
        {road:"South", p:100, color:"#ffffff"},
        {road:"East", p:30, color:"#a78bfa"},
        {road:"East", p:110, color:"#22d3ee"},
        {road:"West", p:20, color:"#ef4444"},
        {road:"West", p:100, color:"#22c55e"}
    ];

    function light(x,y,road) {

        ctx.fillStyle = "#111827";
        ctx.fillRect(x-12,y-25,24,50);

        ctx.beginPath();
        ctx.arc(x,y-12,8,0,Math.PI*2);
        ctx.fillStyle =
            signals[road]==="GREEN" ? "#475569":"#ef4444";
        ctx.fill();

        ctx.beginPath();
        ctx.arc(x,y+12,8,0,Math.PI*2);
        ctx.fillStyle =
            signals[road]==="GREEN" ? "#22c55e":"#475569";
        ctx.fill();
    }

    function draw() {

        ctx.fillStyle = "#166534";
        ctx.fillRect(0,0,850,500);

        ctx.fillStyle = "#334155";
        ctx.fillRect(345,0,160,500);
        ctx.fillRect(0,170,850,160);

        ctx.strokeStyle = "#f8fafc";
        ctx.lineWidth = 2;
        ctx.setLineDash([18,15]);

        ctx.beginPath();
        ctx.moveTo(425,0);
        ctx.lineTo(425,170);
        ctx.moveTo(425,330);
        ctx.lineTo(425,500);
        ctx.moveTo(0,250);
        ctx.lineTo(345,250);
        ctx.moveTo(505,250);
        ctx.lineTo(850,250);
        ctx.stroke();

        ctx.setLineDash([]);

        ctx.fillStyle = "#ffffff";
        ctx.font = "bold 18px Arial";

        ctx.fillText("NORTH",240,40);
        ctx.fillText("SOUTH",520,475);
        ctx.fillText("WEST",20,150);
        ctx.fillText("EAST",760,355);

        light(325,140,"North");
        light(525,360,"South");
        light(535,150,"East");
        light(315,350,"West");

        cars.forEach(car => {

            let vertical =
                car.road==="North" ||
                car.road==="South";

            let limit = vertical ? 500 : 850;
            let stop = vertical ? 125 : 300;
            let green = signals[car.road]==="GREEN";

            let blocked = cars.some(other =>
                other !== car &&
                other.road === car.road &&
                other.p > car.p &&
                other.p-car.p < 65
            );

            if (!blocked &&
                (green || car.p < stop || car.p > stop+5)) {
                car.p += 1.5;
            }

            if (car.p > limit+60) {
                car.p = -60;
            }

            let x,y,w,h;

            if(car.road==="North"){
                x=380; y=car.p; w=25; h=45;
            }
            else if(car.road==="South"){
                x=450; y=500-car.p-45; w=25; h=45;
            }
            else if(car.road==="West"){
                x=car.p; y=275; w=45; h=25;
            }
            else {
                x=850-car.p-45; y=205; w=45; h=25;
            }

            ctx.fillStyle=car.color;
            ctx.fillRect(x,y,w,h);

            ctx.fillStyle="#172033";
            ctx.fillRect(x+5,y+5,w-10,h-10);

        });

        requestAnimationFrame(draw);
    }

    draw();

    </script>
    </body>
    </html>
    """

    html = html.replace("SIGNAL_DATA", data)

    components.html(html, height=620)