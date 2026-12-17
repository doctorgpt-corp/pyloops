from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.campaign_delete_failure_response_details import CampaignDeleteFailureResponseDetails


T = TypeVar("T", bound="CampaignDeleteFailureResponse")


@_attrs_define
class CampaignDeleteFailureResponse:
    """
    Attributes:
        message (str):
        details (CampaignDeleteFailureResponseDetails): What filters by the campaign.
    """

    message: str
    details: CampaignDeleteFailureResponseDetails
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        message = self.message

        details = self.details.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "message": message,
                "details": details,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.campaign_delete_failure_response_details import CampaignDeleteFailureResponseDetails  # noqa: PLC0415

        d = dict(src_dict)
        message = d.pop("message")

        details = CampaignDeleteFailureResponseDetails.from_dict(d.pop("details"))

        campaign_delete_failure_response = cls(
            message=message,
            details=details,
        )

        campaign_delete_failure_response.additional_properties = d
        return campaign_delete_failure_response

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
