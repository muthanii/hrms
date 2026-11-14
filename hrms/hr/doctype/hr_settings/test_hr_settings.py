# Copyright (c) 2018, Frappe Technologies Pvt. Ltd. and Contributors
# See license.txt

import frappe

from hrms.tests.utils import HRMSTestSuite


class TestHRSettings(HRMSTestSuite):
	def test_reminder_time_must_be_a_whole_hour(self):
		hr_settings = frappe.get_doc("HR Settings")

		# the hourly job runs on the hour, so a time like 23:30 could never be reached
		hr_settings.reminder_time = "23:30:00"
		self.assertRaises(frappe.ValidationError, hr_settings.save)

		hr_settings.reminder_time = "09:00:00"
		hr_settings.save()
