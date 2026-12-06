# Native fish completion for the single supported Windows VM (Nano11).
complete -c win -f
complete -c win -n 'test (count (commandline -opc)) -eq 1' -a '11 start stop force-stop status current logs menu here reconnect restart rdp switch select help' -d 'Windows VM action'
complete -c win -n 'test (count (commandline -opc)) -eq 2; and contains -- (commandline -opc)[2] switch select use' -a '11' -d 'Installed backend'
complete -c win -n 'test (count (commandline -opc)) -eq 2; and contains -- (commandline -opc)[2] 11 win11 nano' -a 'start stop force-stop status logs menu here reconnect restart rdp help' -d 'Nano11 action'
