// SPDX-License-Identifier: MIT
pragma solidity ^0.8.20;

contract CarbonToken {

    string public name = "Carbon Credit";
    string public symbol = "CO2";
    uint public totalSupply;

    address public admin;

    mapping(address => uint) public balanceOf;

    constructor() {
        admin = msg.sender;
    }

    modifier onlyAdmin() {
        require(msg.sender == admin, "Not admin");
        _;
    }

    event Transfer(address indexed from, address indexed to, uint amount);
    event Mint(address indexed to, uint amount);

    function mint(address to, uint amount) public onlyAdmin {
        balanceOf[to] += amount;
        totalSupply += amount;

        emit Mint(to, amount);
        emit Transfer(address(0), to, amount);
    }

    function transfer(address to, uint amount) public {
        require(balanceOf[msg.sender] >= amount, "Insufficient balance");

        balanceOf[msg.sender] -= amount;
        balanceOf[to] += amount;

        emit Transfer(msg.sender, to, amount);
    }
}