import streamlit as st
import serial
import time
import re

# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="KRISHIQ | Agricultural Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =====================================================
# 2. ARDUINO SENSOR READING FUNCTION
# =====================================================

def read_arduino_data():

    try:
        with serial.Serial(
            port="COM4",
            baudrate=9600,
            timeout=2
        ) as arduino:

            time.sleep(2)
            latest_data = None

            for _ in range(8):

                line = arduino.readline().decode(
                    "utf-8",
                    errors="ignore"
                ).strip()

                match = re.search(
                    r"Temperature:\s*([\d.]+)\s*C\s*\|\s*Humidity:\s*([\d.]+)%\s*\|\s*Soil:\s*([\d.]+)%",
                    line
                )

                if match:
                    latest_data = {
                        "temperature": float(match.group(1)),
                        "humidity": float(match.group(2)),
                        "soil": float(match.group(3))
                    }
                    break

            return latest_data

    except Exception as error:
        st.error(f"Arduino connection error: {error}")
        return None


# =====================================================
# 3. TOMATO LEAF AI MODEL
# =====================================================

@st.cache_resource
def load_tomato_model():

    from transformers import pipeline

    model_id = "oshriagronov/tomadoc-mythos"

    classifier = pipeline(
        "image-classification",
        model=model_id
    )

    return classifier


# =====================================================
# 4. CUSTOM STYLING
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #F7F8F5;
    color: #24352B;
}

#MainMenu, footer {
    visibility: hidden;
}

header {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 2.5rem;
    padding-bottom: 3rem;
}

[data-testid="stSidebar"] {
    background-color: #173B2B;
}

[data-testid="stSidebar"] * {
    color: #F3F5EF !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    font-size: 14px;
}

h1, h2, h3 {
    color: #193B2C !important;
}

.eyebrow {
    color: #718675;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: 12px;
}

.intro-text {
    font-size: 15px;
    line-height: 1.8;
    color: #68766C;
}

.status-panel {
    background: #EDF1EA;
    padding: 22px;
    border-left: 3px solid #52775B;
    border-radius: 3px;
}

.status-label {
    font-size: 11px;
    color: #78877C;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.status-value {
    font-size: 18px;
    font-weight: 650;
    color: #294B36;
    margin-bottom: 16px;
}

.module-description {
    color: #78857B;
    font-size: 13px;
}

.footer {
    border-top: 1px solid #DCE2DA;
    margin-top: 55px;
    padding-top: 18px;
    color: #89958B;
    font-size: 11px;
}

</style>
""", unsafe_allow_html=True)


# =====================================================
# 5. SIDEBAR
# =====================================================

st.sidebar.title("🌱 KRISHIQ")
st.sidebar.caption("AGRICULTURAL INTELLIGENCE")
st.sidebar.divider()

st.sidebar.caption("WORKSPACE")

pages = [
    "Dashboard",
    "Plant Monitoring",
    "AI Disease Detection",
    "Quantum Lab",
    "Crop Yield Prediction",
    "About KRISHIQ"
]

page = st.sidebar.radio(
    "Navigate",
    pages,
    label_visibility="collapsed"
)

st.sidebar.divider()

st.sidebar.caption("PROJECT TECHNOLOGIES")
st.sidebar.write("Artificial Intelligence")
st.sidebar.write("Internet of Things")
st.sidebar.write("Quantum Computing")


# =====================================================
# 6. REUSABLE PAGE HEADER
# =====================================================

def page_header(category, heading, description):

    st.caption(category)
    st.title(heading)
    st.write(description)
    st.divider()


# =====================================================
# 7. DASHBOARD
# =====================================================

if page == "Dashboard":

    left, right = st.columns([2.2, 1])

    with left:

        st.caption("AGRICULTURAL TECHNOLOGY · PROJECT OVERVIEW")

        st.markdown(
            "<h1 style='font-size:46px; line-height:1.15;'>"
            "Intelligence for<br>a growing world."
            "</h1>",
            unsafe_allow_html=True
        )

        st.markdown(
            """
            <p class="intro-text">
            KRISHIQ explores the intersection of Artificial Intelligence,
            Internet of Things and Quantum Computing to support smarter
            plant health analysis and agricultural decision-making.
            </p>
            """,
            unsafe_allow_html=True
        )

    with right:

        st.markdown(
            '<div class="status-panel">',
            unsafe_allow_html=True
        )

        st.caption("CURRENT PROJECT")
        st.subheader("KRISHIQ")

        st.caption("PRIMARY FOCUS")
        st.write("Plant Intelligence")

        st.caption("DEVELOPMENT STAGE")
        st.write("Prototype")

        st.markdown('</div>', unsafe_allow_html=True)

    st.write("")
    st.divider()

    st.subheader("Platform Overview")

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("Core Technologies", "03")

    with col2:
        st.metric("Project Modules", "04")

    with col3:
        st.metric("Application", "01")

    with col4:
        st.metric("Interface Status", "Active")

    st.write("")
    st.divider()

    st.subheader("Project Modules")
    st.caption("Explore the four major areas of the KRISHIQ platform.")

    modules = [
        (
            "01",
            "Plant Monitoring",
            "Environmental monitoring through temperature, humidity, soil moisture and light sensors.",
            "IoT"
        ),
        (
            "02",
            "AI Disease Detection",
            "Image-based analysis designed to identify possible tomato leaf diseases.",
            "Artificial Intelligence"
        ),
        (
            "03",
            "Quantum Lab",
            "An experimental space for exploring quantum computing concepts and Qiskit simulations.",
            "Quantum Computing"
        ),
        (
            "04",
            "Crop Yield Prediction",
            "A planned predictive module exploring agricultural data and crop yield estimation.",
            "Predictive Analytics"
        )
    ]

    for number, name, description, technology in modules:

        col1, col2, col3 = st.columns([0.15, 2.5, 1])

        with col1:
            st.caption(number)

        with col2:
            st.markdown(f"**{name}**")
            st.caption(description)

        with col3:
            st.caption(technology)

        st.divider()

    st.subheader("Technology Architecture")

    a, b, c = st.columns(3)

    with a:
        st.markdown("### 🧠 Artificial Intelligence")
        st.write(
            "Image classification and data-driven analysis "
            "for plant health assessment."
        )

    with b:
        st.markdown("### 🌿 Internet of Things")
        st.write(
            "Sensor-based collection of environmental "
            "and plant-growth parameters."
        )

    with c:
        st.markdown("### ⚛️ Quantum Computing")
        st.write(
            "Exploration of quantum circuits and computational "
            "simulations using Qiskit."
        )


# =====================================================
# 8. PLANT MONITORING — ARDUINO
# =====================================================

elif page == "Plant Monitoring":

    page_header(
        "IOT · ENVIRONMENTAL DATA",
        "Plant Monitoring",
        "Monitor environmental conditions surrounding the plant through connected sensor modules."
    )

    st.subheader("Live Arduino Sensor Data")

    st.caption("Arduino Uno · COM4 · 9600 baud")

    if st.button("Refresh Sensor Readings", type="primary"):

        with st.spinner("Reading Arduino sensors..."):

            sensor_data = read_arduino_data()

        if sensor_data is not None:

            st.session_state["arduino_sensor_data"] = sensor_data

            st.success("Sensor readings received successfully!")

        else:

            st.warning(
                "No valid readings received. Check the Arduino USB "
                "connection, COM4 port and uploaded Arduino sketch."
            )

    sensor_data = st.session_state.get("arduino_sensor_data")

    st.divider()

    st.subheader("Environmental Parameters")

    col1, col2, col3 = st.columns(3)

    if sensor_data:

        with col1:
            st.metric(
                "Temperature",
                f"{sensor_data['temperature']:.1f} °C"
            )

        with col2:
            st.metric(
                "Humidity",
                f"{sensor_data['humidity']:.1f} %"
            )

        with col3:
            st.metric(
                "Soil Moisture",
                f"{sensor_data['soil']:.1f} %"
            )

    else:

        with col1:
            st.metric("Temperature", "-- °C")

        with col2:
            st.metric("Humidity", "-- %")

        with col3:
            st.metric("Soil Moisture", "-- %")

    st.divider()

    st.subheader("Sensor Information")

    sensor_status = {
        "Sensor": [
            "DHT11",
            "Soil Moisture Sensor",
            "Photoresistor"
        ],
        "Parameter": [
            "Temperature and humidity",
            "Soil moisture level",
            "Ambient light"
        ],
        "Status": [
            "Connected" if sensor_data else "Awaiting data",
            "Connected" if sensor_data else "Awaiting data",
            "Pending integration"
        ]
    }

    st.dataframe(
        sensor_status,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Why Environmental Monitoring?")

    st.write(
        "Temperature, humidity, soil moisture and light influence "
        "plant growth. Monitoring these parameters can help identify "
        "environmental conditions that may require attention."
    )

    if sensor_data:
        st.caption(
            "Readings are received directly from your Arduino Uno. "
            "Soil moisture percentage is an approximate, uncalibrated value."
        )


# =====================================================
# 9. AI DISEASE DETECTION
# =====================================================

elif page == "AI Disease Detection":

    page_header(
        "ARTIFICIAL INTELLIGENCE · IMAGE ANALYSIS",
        "Plant Disease Detection",
        "Upload a tomato leaf image for AI-powered plant health analysis."
    )

    st.subheader("Tomato Leaf Image Analysis")

    st.write(
        "Upload a clear tomato leaf photograph. "
        "KRISHIQ will use its trained image classification "
        "model to analyse the image."
    )

    uploaded_file = st.file_uploader(
        "Upload Tomato Leaf Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_file is not None:

        try:

            from PIL import Image

            leaf_image = Image.open(uploaded_file).convert("RGB")

            st.image(
                leaf_image,
                caption="Uploaded Tomato Leaf",
                use_container_width=True
            )

            if st.button("Analyse Leaf Image", type="primary"):

                try:

                    with st.spinner(
                        "Loading AI model and analysing image..."
                    ):

                        classifier = load_tomato_model()

                        predictions = classifier(leaf_image)

                    if not predictions:
                        st.warning("The model returned no predictions.")

                    else:

                        st.success("Image analysis completed!")

                        st.divider()

                        st.subheader("AI Classification Results")

                        best_prediction = predictions[0]

                        st.markdown("### Predicted Category")

                        st.success(best_prediction["label"])

                        confidence = best_prediction["score"] * 100

                        st.metric(
                            "Model Confidence",
                            f"{confidence:.2f}%"
                        )

                        st.divider()

                        st.subheader("Other Model Predictions")

                        for prediction in predictions[:3]:

                            st.write(f"**{prediction['label']}**")

                            st.progress(
                                float(prediction["score"])
                            )

                            st.caption(
                                f"Confidence: {prediction['score'] * 100:.2f}%"
                            )

                        st.info(
                            "These are experimental AI classification results. "
                            "Model confidence is not the same as diagnostic accuracy."
                        )

                except Exception as error:

                    st.error(f"AI model error: {error}")

        except Exception as error:

            st.error(f"Unable to open image: {error}")

    else:

        st.info(
            "Upload a tomato leaf image to begin AI analysis."
        )

    st.divider()

    st.subheader("Analysis Workflow")

    st.write("1. Upload a tomato leaf image.")
    st.write("2. Process the image using the classification model.")
    st.write("3. Display the predicted disease category.")
    st.write("4. Present the model's prediction confidence.")


# =====================================================
# 10. QUANTUM LAB — QISKIT
# =====================================================

elif page == "Quantum Lab":

    page_header(
        "QUANTUM COMPUTING · QISKIT",
        "Quantum Lab",
        "Explore quantum circuit simulations using sample agricultural parameters."
    )

    st.markdown("### Quantum Agricultural Data Encoding")

    st.write(
        "This experiment encodes sample soil moisture and humidity "
        "values into a two-qubit quantum circuit. The circuit "
        "uses quantum gates, entanglement and measurement."
    )

    st.divider()

    st.subheader("01 · Input Parameters")

    col1, col2 = st.columns(2)

    with col1:
        soil_moisture = st.slider(
            "Soil Moisture (%)",
            min_value=0,
            max_value=100,
            value=45
        )

    with col2:
        humidity = st.slider(
            "Humidity (%)",
            min_value=0,
            max_value=100,
            value=60
        )

    st.caption(
        "Demonstration inputs only. These are not live Arduino readings."
    )

    st.divider()

    st.subheader("02 · Quantum Circuit Simulation")

    if st.button("Run Quantum Simulation", type="primary"):

        try:

            import math
            import pandas as pd

            from qiskit import QuantumCircuit, transpile
            from qiskit_aer import AerSimulator

            soil_angle = (soil_moisture / 100) * math.pi
            humidity_angle = (humidity / 100) * math.pi

            circuit = QuantumCircuit(2)

            circuit.ry(soil_angle, 0)
            circuit.ry(humidity_angle, 1)
            circuit.cx(0, 1)
            circuit.ry(soil_angle / 2, 1)

            circuit.measure_all()

            simulator = AerSimulator()

            compiled_circuit = transpile(
                circuit,
                simulator
            )

            result = simulator.run(
                compiled_circuit,
                shots=1024
            ).result()

            counts = result.get_counts()

            st.success("Quantum simulation completed successfully!")

            st.divider()

            st.subheader("03 · Quantum Circuit")

            st.code(
                str(circuit.draw(output="text")),
                language="text"
            )

            st.divider()

            st.subheader("04 · Measurement Results")

            outcomes = ["00", "01", "10", "11"]

            result_data = pd.DataFrame({
                "Quantum State": [
                    f"|{state}⟩" for state in outcomes
                ],
                "Measurements": [
                    counts.get(state, 0)
                    for state in outcomes
                ],
                "Probability (%)": [
                    round(counts.get(state, 0) / 1024 * 100, 2)
                    for state in outcomes
                ]
            })

            st.dataframe(
                result_data,
                use_container_width=True,
                hide_index=True
            )

            st.subheader("05 · Quantum Probability Distribution")

            chart_data = pd.DataFrame({
                "Quantum State": [
                    f"|{state}⟩" for state in outcomes
                ],
                "Probability (%)": [
                    counts.get(state, 0) / 1024 * 100
                    for state in outcomes
                ]
            })

            st.bar_chart(
                chart_data.set_index("Quantum State")
            )

            st.divider()

            st.subheader("Simulation Summary")

            m1, m2, m3 = st.columns(3)

            with m1:
                st.metric("Qubits", "02")

            with m2:
                st.metric("Shots", "1,024")

            with m3:
                st.metric("Possible States", "04")

            st.divider()

            st.subheader("Interpretation")

            st.write(
                "The selected agricultural parameters are encoded "
                "into qubit rotations. A controlled-NOT gate creates "
                "entanglement between the qubits. The simulator then "
                "measures the circuit to produce a probability distribution."
            )

            st.info(
                "These results demonstrate quantum circuit operations "
                "using a classical simulator. They are not disease "
                "probabilities or crop-yield predictions."
            )

        except ImportError:

            st.error(
                "Qiskit or Qiskit Aer is missing. Install using: "
                "python -m pip install qiskit qiskit-aer"
            )

        except Exception as error:

            st.error(f"Quantum simulation error: {error}")

    else:

        st.info(
            "Adjust the agricultural parameters and click "
            "'Run Quantum Simulation' to execute the circuit."
        )

    st.divider()

    st.subheader("Quantum Computing Concepts")

    concepts = [
        ("Qubits", "The fundamental units of quantum information."),
        ("Superposition", "A qubit can represent a combination of basis states."),
        ("Entanglement", "Quantum correlations between multiple qubits."),
        ("Measurement", "Observing a quantum state produces a classical outcome.")
    ]

    for name, description in concepts:

        with st.container(border=True):
            st.markdown(f"**{name}**")
            st.caption(description)


# =====================================================
# 11. CROP YIELD PREDICTION
# =====================================================

elif page == "Crop Yield Prediction":

    page_header(
        "PREDICTIVE ANALYTICS · AGRICULTURE",
        "Crop Yield Prediction",
        "Explore how agricultural and environmental data can support crop yield estimation."
    )

    st.info(
        "This module is under development. It will explore "
        "the relationship between environmental conditions, "
        "plant health and crop yield."
    )

    parameters = [
        ("Environmental Data", "Temperature, humidity and light."),
        ("Soil Conditions", "Soil moisture and related parameters."),
        ("Plant Health", "Information from the disease detection module."),
        ("Crop Information", "Crop type and relevant growth data.")
    ]

    st.subheader("Planned Input Parameters")

    for name, description in parameters:

        with st.container(border=True):
            st.markdown(f"**{name}**")
            st.caption(description)

    st.divider()

    st.subheader("Development Roadmap")

    st.write("01 · Data collection")
    st.write("02 · Dataset preparation")
    st.write("03 · Predictive model development")
    st.write("04 · Result visualisation")


# =====================================================
# 12. ABOUT KRISHIQ
# =====================================================

elif page == "About KRISHIQ":

    page_header(
        "PROJECT INFORMATION",
        "About KRISHIQ",
        "Quantum-enhanced artificial intelligence for plant disease and crop yield prediction."
    )

    st.subheader("The Project")

    st.write(
        "KRISHIQ is an agricultural technology prototype that "
        "explores the integration of Artificial Intelligence, "
        "Internet of Things and Quantum Computing."
    )

    st.write(
        "Its objective is to develop a unified platform for plant "
        "health analysis, environmental monitoring and agricultural prediction."
    )

    st.divider()

    st.subheader("Project Objectives")

    objectives = [
        "Monitor environmental parameters using IoT sensors.",
        "Explore AI-based tomato leaf disease classification.",
        "Experiment with quantum computing concepts using Qiskit.",
        "Develop a framework for crop yield prediction.",
        "Present relevant information through a unified web interface."
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.divider()

    st.subheader("Technology Stack")

    technologies = {
        "Technology": [
            "Python",
            "Streamlit",
            "Arduino Uno",
            "Artificial Intelligence",
            "Qiskit"
        ],
        "Application": [
            "Core programming",
            "Web application",
            "Sensor integration",
            "Plant image classification",
            "Quantum circuit experiments"
        ]
    }

    st.dataframe(
        technologies,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.subheader("Project Vision")

    st.write(
        "To explore how emerging computational technologies "
        "can contribute to accessible, data-driven agricultural solutions."
    )


# =====================================================
# 13. FOOTER
# =====================================================

st.divider()

st.caption(
    "KRISHIQ · AGRICULTURAL INTELLIGENCE                         AI · IoT · QUANTUM"
)
