import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Totally Safe Wheel of Fortune", page_icon="🎡", layout="centered")

st.title("🎡 Spin the Wheel of Fortune!")
st.write("Spin the wheel to win amazing prizes like an iPad, a trip to Hawaii, or cold hard cash! 100% real, no scam.")

# The magic happens in JavaScript because Streamlit's backend python can't handle real-time animations or audio triggers well.
html_code = """
<!DOCTYPE html>
<html>
<head>
    <style>
        body {
            font-family: sans-serif;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            background-color: #111;
            color: white;
        }
        #canvas {
            border: 5px solid #fff;
            border-radius: 50%;
            box-shadow: 0 0 20px rgba(255,255,255,0.2);
            transition: transform 4s cubic-bezier(0.1, 0.8, 0.1, 1);
        }
        #spin-btn {
            margin-top: 20px;
            padding: 12px 30px;
            font-size: 18px;
            font-weight: bold;
            background-color: #ff4b4b;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }
        #spin-btn:hover { background-color: #ff3333; }
        #jumpscare-overlay {
            position: fixed;
            top: 0; left: 0; width: 100vw; height: 100vh;
            background-color: black;
            display: none;
            justify-content: center;
            align-items: center;
            z-index: 9999;
        }
        #jumpscare-img {
            width: 100%;
            height: 100%;
            object-fit: cover;
        }
    </style>
</head>
<body>

    <canvas id="canvas" width="400" height="400"></canvas>
    <button id="spin-btn" onclick="spinWheel()">SPIN FOR PRIZES!</button>

    <div id="jumpscare-overlay">
        <!-- Replace this URL with whatever terrifying image you want -->
        <img id="jumpscare-img" src="https://images.unsplash.com/photo-1509248961158-e54f6934749c?q=80&w=1000" alt="BOO!">
    </div>

    <!-- Screaming audio -->
    <audio id="scream-audio" src="https://www.soundjay.com/human/sounds/shriek-1.mp3" preload="auto"></audio>

    <script>
        const canvas = document.getElementById('canvas');
        const ctx = canvas.getContext('2d');
        const prizes = ["$10,000", "iPad Pro", "Free Pizza", "Trip to Bali", "New Car", "iPhone 15"];
        const colors = ["#FF5733", "#33FF57", "#3357FF", "#F3FF33", "#FF33F3", "#33FFF0"];
        
        const numSegments = prizes.length;
        const anglePerSegment = (2 * Math.PI) / numSegments;

        // Draw the wheel
        for (let i = 0; i < numSegments; i++) {
            ctx.beginPath();
            ctx.moveTo(200, 200);
            ctx.arc(200, 200, 200, i * anglePerSegment, (i + 1) * anglePerSegment);
            ctx.fillStyle = colors[i];
            ctx.fill();
            ctx.stroke();

            // Add text labels
            ctx.save();
            ctx.translate(200, 200);
            ctx.rotate(i * anglePerSegment + anglePerSegment / 2);
            ctx.fillStyle = "#000";
            ctx.font = "bold 16px sans-serif";
            ctx.textAlign = "right";
            ctx.fillText(prizes[i], 180, 10);
            ctx.restore();
        }

        let currentRotation = 0;

        function spinWheel() {
            const btn = document.getElementById('spin-btn');
            btn.disabled = true; // Stop them from clicking twice
            
            // Spin a random amount between 5 and 10 full rotations
            const extraDegrees = Math.floor(Math.random() * 360);
            const totalSpin = (360 * (5 + Math.floor(Math.random() * 5))) + extraDegrees;
            currentRotation += totalSpin;

            canvas.style.transform = `rotate(${currentRotation}deg)`;

            // Wait 4 seconds (matching the CSS transition) then trigger the scare
            setTimeout(() => {
                const overlay = document.getElementById('jumpscare-overlay');
                const audio = document.getElementById('scream-audio');
                
                overlay.style.display = 'flex';
                audio.play().catch(e => console.log("Audio play blocked by browser policy. User needs to interact first."));
                
                // Flash the screen like crazy
                let flash = true;
                setInterval(() => {
                    overlay.style.backgroundColor = flash ? 'red' : 'black';
                    flash = !flash;
                }, 100);

            }, 4000);
        }
    </script>
</body>
</html>
"""

# Render the HTML block inside Streamlit
components.html(html_code, height=500, scrolling=False)

st.caption("Disclaimer: We are not responsible for any broken monitors, spilled coffee, or soiled trousers.")