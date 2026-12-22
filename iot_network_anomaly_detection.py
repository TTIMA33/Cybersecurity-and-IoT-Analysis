    # Generate flags.csv using deterministic rule‑based classification
    # ----------------------------------------------------------------------
    with open(flags_out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([
            "device_id",
            "port_scan_flag",
            "high_fanout_flag",
            "high_volume_flag"
        ])

        for dev in devices:
            ports = len(unique_dst_ports[dev])
            ips = len(unique_dst_ips[dev])
            bytes_total = total_bytes[dev]

            # Rule‑based flags
            port_scan_flag = 1 if ports >= 20 else 0
            high_fanout_flag = 1 if ips >= 30 else 0
            high_volume_flag = 1 if bytes_total >= 2_000_000 else 0

            writer.writerow([
                dev,
                port_scan_flag,
                high_fanout_flag,
                high_volume_flag
            ])

    print("Processing complete. Output files written:")
    print(" - device_summary.csv")
    print(" - flags.csv")


if __name__ == "__main__":
    main()
