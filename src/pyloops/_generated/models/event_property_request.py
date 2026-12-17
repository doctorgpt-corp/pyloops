from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define

from ..models.event_property_request_type import EventPropertyRequestType

T = TypeVar("T", bound="EventPropertyRequest")


@_attrs_define
class EventPropertyRequest:
    """
    Attributes:
        name (str): The name of the event property. Names are case-sensitive and cannot contain `{`, `}` or `:`. Leading
            and trailing spaces are removed.
        type_ (EventPropertyRequestType): The type of the event property value.
    """

    name: str
    type_: EventPropertyRequestType

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        type_ = self.type_.value

        field_dict: dict[str, Any] = {}

        field_dict.update(
            {
                "name": name,
                "type": type_,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name")

        type_ = EventPropertyRequestType(d.pop("type"))

        event_property_request = cls(
            name=name,
            type_=type_,
        )

        return event_property_request
