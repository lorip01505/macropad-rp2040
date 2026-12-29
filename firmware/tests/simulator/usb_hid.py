"""Stand-in for the USB side: keeps every report the computer would receive."""

reports = []


class Device:
    def __init__(self, name, usage_page, usage):
        self.name = name
        self.usage_page = usage_page
        self.usage = usage

    def send_report(self, report, report_id=None):
        reports.append((self.name, bytes(report)))

    def get_last_received_report(self, report_id=None):
        return None


devices = (
    Device("keyboard", 0x01, 0x06),
    Device("mouse", 0x01, 0x02),
    Device("media", 0x0C, 0x01),
)
