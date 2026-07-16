import os
import signal
import subprocess
import sys

class SystemLifecycle:
    def __init__(self):
        self.ai_proc = None
        self.bin_path = os.path.expanduser("~/lead_finder_proto_copy/bin/llama-server")
        self.model_path = os.path.expanduser("~/lead_finder_proto_copy/models/vlm_model.gguf")

    def start_sidecar(self):
        """Spawns the C++ daemon in a new process group"""
        if os.path.exists(self.bin_path) and not self.ai_proc:
            self.ai_proc = subprocess.Popen(
                [self.bin_path, "-m", self.model_path, "--port", "8080", "-t", "6"],
                preexec_fn=os.setpgrp, 
                stdout=subprocess.DEVNULL,
                stderr=subprocess.STDOUT
            )
            print(f"Inference Sidecar Active. PID: {self.ai_proc.pid}")

    def nuke(self):
        """SIGKILL process group to clear 6GB RAM instantly"""
        if self.ai_proc:
            try:
                os.killpg(os.getpgid(self.ai_proc.pid), signal.SIGKILL)
            except:
                pass
        os.system("termux-wake-unlock")
        print("Hardware Resources Offloaded.")
