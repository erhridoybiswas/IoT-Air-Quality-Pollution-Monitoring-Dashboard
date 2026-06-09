import threading
from python_simulation.simulator import start_simulation
from python_simulation.app import app

if __name__ == "__main__":
    # Start background simulation thread
    sim_thread = threading.Thread(target=start_simulation, daemon=True)
    sim_thread.start()

    # Run Flask web server
    app.run(debug=True, host="0.0.0.0", port=5000)