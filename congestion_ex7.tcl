# Define Network Simulator Instance
set ns [new Simulator]

# Define Trace and NAM Files
set tracefile [open congestion.tr w]
$ns trace-all $tracefile

set namfile [open congestion.nam w]
$ns namtrace-all $namfile

# Create Nodes
set n0 [$ns node]
set n1 [$ns node]

# Create Link between Nodes with Bandwidth and Delay
$ns duplex-link $n0 $n1 1Mb 10ms DropTail

# Define TCP Agent and Traffic
set tcp [new Agent/TCP]
$ns attach-agent $n0 $tcp

set sink [new Agent/TCPSink]
$ns attach-agent $n1 $sink
$ns connect $tcp $sink

set ftp [new Application/FTP]
$ftp attach-agent $tcp
$ftp set type_ FTP

# Schedule Events
$ns at 0.1 "$ftp start"
$ns at 4.0 "$ftp stop"
$ns at 5.0 "finish"

proc finish {} {
    global ns tracefile namfile
    $ns flush-trace
    close $tracefile
    close $namfile
    exec nam congestion.nam &
    exit 0
}

# Run Simulation
$ns run
