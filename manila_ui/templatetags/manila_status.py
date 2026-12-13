#    Licensed under the Apache License, Version 2.0 (the "License"); you may
#    not use this file except in compliance with the License. You may obtain
#    a copy of the License at
#
#         http://www.apache.org/licenses/LICENSE-2.0
#
#    Unless required by applicable law or agreed to in writing, software
#    distributed under the License is distributed on an "AS IS" BASIS, WITHOUT
#    WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied. See the
#    License for the specific language governing permissions and limitations
#    under the License.

from django import template
from django.template.defaultfilters import capfirst

from manila_ui.dashboards.admin.share_instances import tables as si_tables
from manila_ui.dashboards.admin.share_servers import tables as server_tables
from manila_ui.dashboards.project.share_groups import tables as sg_tables
from manila_ui.dashboards.project.share_snapshots import tables as ss_tables
from manila_ui.dashboards.project.shares.replicas import tables as r_tables
from manila_ui.dashboards.project.shares import tables as share_tables
from manila_ui.dashboards import utils


register = template.Library()

CHOICES = {
    "share": share_tables.SharesTableBase.STATUS_DISPLAY_CHOICES,
    "replica": r_tables.ReplicasTable.STATUS_DISPLAY_CHOICES,
    "snapshot": ss_tables.ShareSnapshotsTable.STATUS_DISPLAY_CHOICES,
    "share_group": sg_tables.ShareGroupsTable.STATUS_DISPLAY_CHOICES,
    "share_instance": si_tables.ShareInstancesTable.STATUS_DISPLAY_CHOICES,
    "share_server": server_tables.ShareServersTable.STATUS_DISPLAY_CHOICES,
    "rule": utils.RULE_STATE_DISPLAY_CHOICES,
}


@register.filter
def status_label(status, kind):
    """The same name for a status as the tables show, in the user's language"""
    for value, label in CHOICES[kind]:
        if value.lower() == str(status).lower():
            return label
    return capfirst(status)
