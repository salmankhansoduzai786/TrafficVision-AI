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
        background: #071426;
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

    <h2>🚦 Smart Intersection · Animated Vehicle Types</h2>
    <p>Cars · Buses · Trucks · Motorcycles | Educational simulation, not CCTV</p>

    <canvas id="city" width="850" height="500"></canvas>

    <script>

    const signals = SIGNAL_DATA;
    const canvas = document.getElementById("city");
    const ctx = canvas.getContext("2d");

    const cars = [
        {road:"North", p:30, color:"#38bdf8", type:"car"},
        {road:"North", p:110, color:"#facc15", type:"bus"},
        {road:"South", p:20, color:"#f97316", type:"truck"},
        {road:"South", p:100, color:"#ffffff", type:"car"},
        {road:"East", p:30, color:"#a78bfa", type:"motorcycle"},
        {road:"East", p:110, color:"#22d3ee", type:"bus"},
        {road:"West", p:20, color:"#ef4444", type:"car"},
        {road:"West", p:100, color:"#22c55e", type:"truck"}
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

    function vehicle(x,y,w,h,car) {
        ctx.save();
        ctx.translate(x+w/2,y+h/2);
        if (w>h) ctx.rotate(Math.PI/2);
        const len = car.type==="bus"?58:car.type==="truck"?52:car.type==="motorcycle"?28:43;
        const wid = car.type==="motorcycle"?13:25;
        ctx.shadowColor="#020617";ctx.shadowBlur=9;ctx.shadowOffsetY=4;
        ctx.fillStyle=car.color;
        ctx.beginPath();ctx.roundRect(-wid/2,-len/2,wid,len,5);ctx.fill();
        ctx.shadowBlur=0;ctx.shadowOffsetY=0;
        ctx.fillStyle="#0f172a";
        if(car.type==="motorcycle") {
            ctx.fillRect(-4,-4,8,9);
            ctx.fillStyle="#e2e8f0";ctx.fillRect(-3,-12,6,5);ctx.fillRect(-3,9,6,5);
        } else {
            ctx.fillRect(-wid/2+4,-len/2+7,wid-8,8);
            if(car.type==="bus") {
                for(let i=0;i<3;i++)ctx.fillRect(-wid/2+4,-len/2+21+i*10,wid-8,6);
            } else if(car.type==="truck") {
                ctx.fillStyle="#e2e8f0";ctx.fillRect(-wid/2+3,0,wid-6,len/2-5);
            } else ctx.fillRect(-wid/2+4,len/2-16,wid-8,8);
            ctx.fillStyle="#fef3c7";ctx.fillRect(-wid/2+2,-len/2+1,5,3);ctx.fillRect(wid/2-7,-len/2+1,5,3);
        }
        ctx.restore();
    }

    function draw() {

        ctx.fillStyle = "#124637";
        ctx.fillRect(0,0,850,500);

        ctx.fillStyle = "#273449";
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

            vehicle(x,y,w,h,car);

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