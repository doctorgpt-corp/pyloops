from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.event_property_request import EventPropertyRequest


T = TypeVar("T", bound="CreateEventPatternRequest")


@_attrs_define
class CreateEventPatternRequest:
    """
    Attributes:
        event_name (str): The name of the event. Event names are case-sensitive, unique per team, and cannot contain
            `:`. Leading and trailing spaces are removed.
        event_properties (list[EventPropertyRequest] | Unset): The properties of the event. Property names must be
            unique. Default is an empty list.
    """

    event_name: str
    event_properties: list[EventPropertyRequest] | Unset = UNSET

    def to_dict(self) -> dict[str, Any]:
        event_name = self.event_name

        event_properties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.event_properties, Unset):
            event_properties = []
            for event_properties_item_data in self.event_properties:
                event_properties_item = event_properties_item_data.to_dict()
                event_properties.append(event_properties_item)

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "eventName": event_name,
            }
        )
        if event_properties is not UNSET:
            field_dict["eventProperties"] = event_properties

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.event_property_request import EventPropertyRequest  # noqa: PLC0415

        d = dict(src_dict)
        event_name = d.pop("eventName")

        _event_properties = d.pop("eventProperties", UNSET)
        event_properties: list[EventPropertyRequest] | Unset = UNSET
        if _event_properties is not UNSET:
            event_properties = []
            for event_properties_item_data in _event_properties:
                event_properties_item = EventPropertyRequest.from_dict(event_properties_item_data)

                event_properties.append(event_properties_item)

        create_event_pattern_request = cls(
            event_name=event_name,
            event_properties=event_properties,
        )

        return create_event_pattern_request
