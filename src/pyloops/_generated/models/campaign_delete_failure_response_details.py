from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.campaign_delete_failure_response_details_audience_segments_item import (
        CampaignDeleteFailureResponseDetailsAudienceSegmentsItem,
    )
    from ..models.campaign_delete_failure_response_details_campaigns_item import (
        CampaignDeleteFailureResponseDetailsCampaignsItem,
    )
    from ..models.campaign_delete_failure_response_details_workflows_item import (
        CampaignDeleteFailureResponseDetailsWorkflowsItem,
    )


T = TypeVar("T", bound="CampaignDeleteFailureResponseDetails")


@_attrs_define
class CampaignDeleteFailureResponseDetails:
    """What filters by the campaign.

    Attributes:
        campaigns (list[CampaignDeleteFailureResponseDetailsCampaignsItem]): Unsent campaigns (draft, scheduled or
            sending) whose audience filter uses the campaign.
        audience_segments (list[CampaignDeleteFailureResponseDetailsAudienceSegmentsItem]): Segments whose filter uses
            the campaign.
        workflows (list[CampaignDeleteFailureResponseDetailsWorkflowsItem]): Workflows with an audience filter that uses
            the campaign.
    """

    campaigns: list[CampaignDeleteFailureResponseDetailsCampaignsItem]
    audience_segments: list[CampaignDeleteFailureResponseDetailsAudienceSegmentsItem]
    workflows: list[CampaignDeleteFailureResponseDetailsWorkflowsItem]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        campaigns = []
        for campaigns_item_data in self.campaigns:
            campaigns_item = campaigns_item_data.to_dict()
            campaigns.append(campaigns_item)

        audience_segments = []
        for audience_segments_item_data in self.audience_segments:
            audience_segments_item = audience_segments_item_data.to_dict()
            audience_segments.append(audience_segments_item)

        workflows = []
        for workflows_item_data in self.workflows:
            workflows_item = workflows_item_data.to_dict()
            workflows.append(workflows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "campaigns": campaigns,
                "audienceSegments": audience_segments,
                "workflows": workflows,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_delete_failure_response_details_audience_segments_item import (
            CampaignDeleteFailureResponseDetailsAudienceSegmentsItem,  # noqa: PLC0415
        )
        from ..models.campaign_delete_failure_response_details_campaigns_item import (
            CampaignDeleteFailureResponseDetailsCampaignsItem,  # noqa: PLC0415
        )
        from ..models.campaign_delete_failure_response_details_workflows_item import (
            CampaignDeleteFailureResponseDetailsWorkflowsItem,  # noqa: PLC0415
        )

        d = dict(src_dict)
        campaigns = []
        _campaigns = d.pop("campaigns")
        for campaigns_item_data in _campaigns:
            campaigns_item = CampaignDeleteFailureResponseDetailsCampaignsItem.from_dict(campaigns_item_data)

            campaigns.append(campaigns_item)

        audience_segments = []
        _audience_segments = d.pop("audienceSegments")
        for audience_segments_item_data in _audience_segments:
            audience_segments_item = CampaignDeleteFailureResponseDetailsAudienceSegmentsItem.from_dict(
                audience_segments_item_data
            )

            audience_segments.append(audience_segments_item)

        workflows = []
        _workflows = d.pop("workflows")
        for workflows_item_data in _workflows:
            workflows_item = CampaignDeleteFailureResponseDetailsWorkflowsItem.from_dict(workflows_item_data)

            workflows.append(workflows_item)

        campaign_delete_failure_response_details = cls(
            campaigns=campaigns,
            audience_segments=audience_segments,
            workflows=workflows,
        )

        campaign_delete_failure_response_details.additional_properties = d
        return campaign_delete_failure_response_details

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
