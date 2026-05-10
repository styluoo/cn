# Create Simulator Instance
set ns [new Simulator]
# Define Trace and NAM Files
set tracefile [open tcp_udp.tr w]
$ns trace-all $tracefile
set namfile [open tcp_udp.nam w]
$ns namtrace-all $namfile

# Create Nodes
set n0 [$ns node]
set n1 [$ns node]

# Define Links with Bandwidth and Delay
$ns duplex-link $n0 $n1 1Mb 10ms DropTail

# TCP Agent Setup
set tcp [new Agent/TCP]
$ns attach-agent $n0 $tcp

set sink [new Agent/TCPSink]
$ns attach-agent $n1 $sink
$ns connect $tcp $sink

set ftp [new Application/FTP]
$ftp attach-agent $tcp

# UDP Agent Setup
set udp [new Agent/UDP]
$ns attach-agent $n0 $udp

set null [new Agent/Null]
$ns attach-agent $n1 $null
$ns connect $udp $null
set cbr [new Application/Traffic/CBR]
$cbr attach-agent $udp
$cbr set packet_size_ 500
$cbr set rate_ 1Mb

# Schedule Events
$ns at 0.1 "$ftp start"
$ns at 1.0 "$cbr start"
$ns at 4.0 "$ftp stop"
$ns at 5.0 "$cbr stop"
$ns at 6.0 "finish"
proc finish {} {
    global ns tracefile namfile
    $ns flush-trace
    close $tracefile
    close $namfile
    exec nam tcp_udp.nam &
    exit 0
}
# Run Simulation
$ns run
