# Licensed under the Apache License, Version 2.0 (the "License"); you may
# not use this file except in compliance with the License. You may obtain
# a copy of the License at
#
#      http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
# WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
# License for the specific language governing permissions and limitations
# under the License.

import ddt
import unittest

from django.utils import translation

from manila_ui.templatetags import manila_status


@ddt.ddt
class StatusLabelTests(unittest.TestCase):

    @ddt.data(
        ('available', 'share', 'Available'),
        ('AVAILABLE', 'share', 'Available'),
        ('queued_to_apply', 'rule', 'Waiting to be applied'),
        ('something_new', 'share', 'Something_new'),
        (None, 'share', 'None'),
    )
    @ddt.unpack
    def test_status_label(self, status, kind, expected):
        with translation.override('en'):
            self.assertEqual(
                expected, str(manila_status.status_label(status, kind)))
