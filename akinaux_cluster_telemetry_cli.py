{
  "language": "Python",
  "filename": "akinaux_cluster_telemetry_cli.py",
  "code": "import subprocess\nimport sys\n\ndef get_cpu_usage():\n    return subprocess.check_output(['top', '-bn1', '2', '>/dev/null', '|', 'grep', 'Cpu(s)']).decode('utf-8').split()[3].split('%')[0]\n\ndef get_memory_usage():\n    return subprocess.check_output(['top', '-bn1', '2', '>/dev/null', '|', 'grep', 'Mem(s)']).decode('utf-8').split()[4].split('%')[0]\n\ndef get_node_status():\n    return subprocess.check_output(['hostnamectl', '-s']).decode('utf-8').split()[1]\n\ndef main():\n    cpu_usage = get_cpu_usage()\n    memory_usage = get_memory_usage()\n    node_status = get_node_status()\n    print(f'CPU Usage: {cpu_usage}%\nMemory Usage: {memory_usage}%\nNode Status: {node_status}')\n\if __name__ == '__main__':\n    main()\n",
  "extra_files": []
}
