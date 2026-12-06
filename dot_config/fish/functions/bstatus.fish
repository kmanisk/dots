function bstatus --description 'Show BridgeDev user service status'
    command systemctl --user status bridge-dev.service --no-pager
end
